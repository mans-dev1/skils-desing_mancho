"""Local, offline Studio router. No prompts or file contents are persisted."""
import argparse, json, re, sys, os, secrets, random, hashlib, time
from pathlib import Path
from contextlib import contextmanager
sys.stdout.reconfigure(encoding="utf-8")
ROOT=Path(__file__).resolve().parent
STATE=ROOT/'memory'
MODES={
'редизайн':'Полностью переосмыслить все экраны',
'улучшить':'Доработать, сохранив характер продукта',
'исправить':'Найти и устранить ошибки',
'анимации':'Переработать движение и отклик',
'ускорить':'Оптимизировать без потери качества',
'проверить':'Проверить без изменения проекта',
'обновить':'Обновить общую библиотеку',
'создать':'Создать новый продукт под ключ',
'своё':'Выполнить задание своими словами',
'вернуть':'Безопасно вернуть предыдущую версию'}
ALIASES=dict(zip("improve fix motion optimize audit update create custom restore".split(),list(MODES)[1:]))
ALIASES.update({'свое':'своё','создай':'создать','исправь':'исправить','проверь':'проверить','ускорь':'ускорить','улучши':'улучшить','верни':'вернуть'})
def route(text):
    shortcut=re.match(r'^(?:/|[$])studio-(0[2-9]|10)(?=\s|$)',text.strip(),re.I)
    if shortcut:return tuple(MODES)[int(shortcut[1])-1]
    s=re.sub(r'^(?:/|\$)studio(?=\s|$)','',text.strip(),flags=re.I).strip()
    word=re.split(r'[\s:,]+',s.lower())[0]
    if not word:return 'редизайн'
    if word in ('вернуть','верни','restore','обновить','update') and word!=s.lower() and not re.fullmatch(r'(?:вернуть|верни) (?:предыдущую )?версию|обновить библиотеку',s.lower()):
        return 'своё'
    return ALIASES.get(word,word if word in MODES else 'своё')
def project():
    return hashlib.sha256(os.path.normcase(str(Path.cwd().resolve())).encode()).hexdigest()[:20]
def read():
    p=STATE/'studio.json'
    return json.loads(p.read_text('utf8')) if p.exists() else dict(history=[],rules={})
@contextmanager
def write():
    STATE.mkdir(exist_ok=True,parents=True)
    lock=STATE/'writing'
    for _ in range(50):
        try:lock.mkdir();break
        except FileExistsError:time.sleep(.05)
    else:raise RuntimeError('Память занята, повторите после проверки активного процесса')
    try:
        data=read()
        yield data
        tmp=STATE/'pending.json'
        tmp.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')
        os.replace(tmp,STATE/'studio.json')
    finally:lock.rmdir()
layouts={
'dashboard':'таблица с инспектором|командная строка и реестр|тепловая карта и список|очереди по статусу|мастер-деталь|оперативная шкала времени',
'mobile':'галерея и нижняя панель|карточка с раскрытием|один шаг на экран|лента с якорем|полноэкранный объект и лист|страницы-сцены',
'brand':'журнальные полосы|герой и асимметричный набор|фотографический рассказ|витрина в сетке|типографический плакат|интерактивная демонстрация',
'desktop':'дерево и документ|рабочий холст и инспектор|разделённый вид|панель команд и список|вкладки и свойства|пространство с доками',
'game':'контекстный HUD|диагетические индикаторы|угловая навигация|карта и инвентарь|радиальное меню|полоса событий',
'app':'рабочий список|полотно и инструменты|навигация по объектам|пошаговый поток|обзор и детали|временная лента'}
axes=[
'графит и мята|песок и киноварь|индиго и лёд|чернила и лимон|слива и фарфор|хвоя и медь|белый и кобальт|уголь и коралл|опал и нефрит|сталь и янтарь',
'гуманистический гротеск|геометрический гротеск|антиква и нейтральный текст|узкие заголовки и широкий набор|неогротеск и моноширинные числа|брусковые акценты',
'волосяные разделители|матовые слои|плоские цветовые поля|контурная графика|мягкая глубина|бумажная фактура',
'векторные силуэты|изометрия|линейная графика|плотная типографика|макросъёмка|пиктограммы с заливкой|схемы',
'связанный переход|каскад по приоритету|короткая пружина|проявление маской|сдвиг по оси|смена глубины|раскрытие от точки ввода|ритм по сетке',
'встроенные действия|панель выбора|контекстные команды|сегменты|выбор на холсте|прямое редактирование']
def choices(kind,history,seed):
    rng=random.Random(seed)
    pools=[x.split('|') for x in [layouts[kind],*axes]]
    past=[item['signature'] for item in history[-128:]]
    def overlap(a,b):
        return sum(w for w,x,y in zip([3,1,1,1,1,2,1],a,b) if x==y)
    out=[]
    for i in range(2):
        def risk(s):
            return (max([overlap(s,p) for p in out+past[-5:]] or [0]),max([overlap(s,p) for p in past] or [0]))
        options=[[rng.choice(p) for p in pools] for j in range(180)]
        if out:options=[s for s in options if s[0]!=out[0][0] and s[5]!=out[0][5]]
        out.append(min(options,key=risk))
    return out
def rules(d):
    return [v for k,v in d['rules'].items() if k.startswith(('all/',project()+'/'))]
def inspiration(history):
    # Only read the active design-reference table of contents, never the whole library.
    import zipfile
    index=ROOT/'library/catalog.json'
    if not index.exists():return []
    for row in json.loads(index.read_text('utf8')):
        if row.get('repo')!='VoltAgent/awesome-design-md' or row.get('status')!='source-pack':continue
        pack=ROOT/'library'/row['pack']
        if not pack.is_file():return []
        with zipfile.ZipFile(pack) as z:
            ids={hashlib.sha256((row['url']+'#'+name).encode()).hexdigest()[:12]:name for name in z.namelist() if name.endswith('/DESIGN.md')}
        used={x for h in history[-32:] for x in h.get('sources',[])}
        return random.SystemRandom().sample(list(ids.keys()-used),k=min(3,len(ids.keys()-used)))
    return []
def entry(mode_id):
    return ROOT/'entry'/('studio' if mode_id==1 else f'studio-{mode_id:02}')/'SKILL.md'
def describe(signature):
    """Turn the drawn words into usable tokens, fonts and catalog effects."""
    d=json.loads((ROOT/'library/directions.json').read_text('utf8'))
    layout,palette,font,surface,image,motion,control=signature
    return dict(layout=layout,palette=palette,tokens=d['palettes'][palette],fonts=d['type'][font],surface=surface,
                imagery=image,motion=motion,effects=d['motion'][motion],interaction=control)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['route','menu','topics','ui','ideas','accept','rules','remember'])
    parser.add_argument('value',nargs='?',default='')
    parser.add_argument('--guide', type=int, nargs='+', choices=range(11,36))
    parser.add_argument('--ui',type=int,nargs='+',choices=range(36,44))
    parser.add_argument('--place',nargs='+')
    parser.add_argument('--surface',choices=['show','work','native','game'])
    parser.add_argument('--seed',type=int)
    parser.add_argument('--pick',type=int,choices=[1,2])
    parser.add_argument('--approved-global',action='store_true')
    parser.add_argument('--key')
    parser.add_argument('--sources',nargs='*',default=[])
    a=parser.parse_args()
    if (a.guide or a.ui or a.place) and a.action != 'route':
        parser.error('--guide, --ui and --place require route')
    if a.action=='menu':return MODES
    if a.action=='topics':
        from library.guides import topics
        return {r['id']:r['title'] for r in topics()}
    if a.action=='ui':
        from library.selection import menu
        return menu()
    if a.action=='route':
        m=route(a.value)
        from library.guides import select
        from library.selection import select_ui
        mode_id=list(MODES).index(m)+1
        try:
            ui=select_ui(mode_id,a.ui or (),a.value)
            selection=select(mode_id, a.guide or (), a.value)
            effects={}
            if a.place:
                from library.effects import pick,place_of
                if mode_id not in (1,2,4,6,8,9):raise ValueError('Эффекты доступны в режимах 01, 02, 04, 06, 08 и 09')
                if a.surface in ('native','game'):raise ValueError('Каталог эффектов рассчитан на веб. Для native и game см. references')
                effects=pick([place_of(w) for w in a.place],surface=a.surface)
            if m=='проверить':
                # The original topic source remains intact. Route advice for an audit is read-only.
                selection['audit_only']=True
        except ValueError as error:
            parser.error(str(error))
        return dict(mode=m,goal=MODES[m],instructions=entry(mode_id).as_posix(),effects=effects,project_write=m not in ['проверить','обновить'],
                    rules=rules(read()) if mode_id not in (7,10) else [], ui=ui, **selection)
    if a.action=='rules':return rules(read())
    if a.action=='remember':
        if not a.key or not re.fullmatch('[a-z0-9_-]{1,40}',a.key) or not 2<=len(a.value)<=180 or re.search(r'(?i)password|token|secret|key=|://|@|[\\/]|[\r\n]|[a-z0-9]{24}',a.value):
            parser.error('Нужны короткое обезличенное правило и --key')
        key=('all' if a.approved_global else project())+'/'+a.key
        with write() as d:d['rules'][key]=a.value
        return key
    if a.value not in layouts:parser.error(str(list(layouts)))
    if a.action=='ideas':
        seed=secrets.randbits(48)
        d=read()
        return dict(seed=seed,reference_ids=inspiration(d['history']),revision=len(d['history']),ideas=[describe(s) for s in choices(a.value,d['history'],seed)])
    if a.seed is None or a.pick is None:parser.error('Нужны --seed и --pick')
    with write() as d:
        if a.key!=str(len(d['history'])):parser.error('История изменилась. Сравните варианты заново')
        signature=choices(a.value,d['history'],a.seed)[a.pick-1]
        if len(a.sources)>20 or not all(re.fullmatch('[0-9a-f]{12}',v) for v in a.sources):parser.error('Только ID источников')
        d['history'].append(dict(project=project(),signature=signature,sources=list(dict.fromkeys(a.sources))))
    return describe(signature)
if __name__=='__main__':print(json.dumps(main(),ensure_ascii=False))

