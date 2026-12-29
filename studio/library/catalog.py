"""Studio local read-only source pack. No downloaded scripts are executed."""
import argparse,concurrent.futures as cf,datetime,hashlib,html,io,json,os,pathlib,re,socket,sys,tarfile,tempfile,threading,time,urllib.request,urllib.parse,zipfile
P=pathlib.Path
R=P(__file__).resolve().parent
PACKS=R/'packs'
LAB=R.parent/'lab'
def read(path):return json.loads(path.read_text(encoding='utf8'))
def save(path,x):
    b=json.dumps(x,ensure_ascii=False,indent=1).encode()
    with tempfile.NamedTemporaryFile(dir=R,delete=False) as f:f.write(b)
    os.replace(f.name,path)
def digest(data):return hashlib.sha256(data).hexdigest()
def filehash(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
raw=read(R/'original.json')
fixed={21:'template-vite',23:'threejs-skills',24:'aseprite',33:'particle-emitter',34:'howler.js',36:'playwright',38:'electron',40:'motion-canvas',42:'motion',44:'react-spring',45:'theatre',47:'lottie-web',52:'shifty',54:'anime'}
REPOS={}
def add(repo,kind,platform,purpose,pkg=None,refs=()):
    assert re.fullmatch(r'[\w.-]+/[\w.-]+',repo)
    REPOS[repo]=dict(repo=repo,kind=kind,platform=platform,purpose=purpose,package=pkg,original=[raw[i] for i in refs],url='https://github.com/'+repo)
for i,desc in enumerate([
'UI агентов, ход операций и подтверждения','Иерархия секций, борьба с повторами','Самокритика, контраст, визуальная иерархия','UX, палитры, типографика и паттерны','Первый экран и ритм лендингов','Плотные дашборды и таблицы','Frontend design и тестирование интерфейсов','Выбор направления по референсам','Фирменная композиция и CTA','Тайминг анимации и реакция на ввод']):
    add(raw[2*i].split('github.com/')[1],'ui' if i==0 else 'guide','React' if i==0 else 'Design',desc,None,[2*i,2*i+1])
for line in """20|phaser|WebGL|2D, сцены и спрайты
21|+|Vite|Шаблон проекта Phaser, проверить major движка
22|three|WebGL|3D-сцены и материалы
23|+|Three.js|Камера, свет, шейдеры
24||Desktop|Пиксельная графика, коммерческий редактор
25||Desktop|Пиксельные спрайты
26||Desktop|Тайловые карты TMX
27||Desktop|Дизайн уровней и сущности
28|matter-js|JS|2D, столкновения
29|@dimforge/rapier2d-compat,@dimforge/rapier3d-compat|WASM|Физика 2D/3D, фиксированный шаг
30|pathfinding|JS|Поиск маршрутов в сетке
31|javascript-state-machine|JS|Переходы поведения врага
32|@tweenjs/tween.js|JS|Движение камеры и отклик
33|@pixi/particle-emitter|PixiJS|Частицы, ограничивать число
34|howler|WebAudio|Пространственный звук
35|+|WebAudio|Синтез ретроэффектов
36|playwright|Node|Фоновые проверки браузера
37|vite|Node|Сборка и локальная разработка
38||Desktop|Упаковка веб-приложений
39||CLI|Публикация itch.io только по поручению
40|@motion-canvas/core,@motion-canvas/2d|TS|Графика на временной шкале
41|gifenc|JS|Кодирование GIF
42|motion|Web|Жесты, пружины и переходы
43|@createjs/tweenjs|JS|Анимация свойств объектов
44|@react-spring/web|React|Пружинная модель
45|@theatre/core|Web|Сложные сцены с таймлайном
46|two.js|Canvas|Векторная графика
47|lottie-web|Web|Воспроизведение векторных анимаций
48|ola|JS|Интерполяция показателей
49|mathbox|WebGL|Математические графики
50|konva|Canvas|Редактирование объектов
52|shifty|JS|Кастомные переходы свойств
53|lume|WebGL|Декларативные 3D-сцены
54|animejs|Web|Таймлайны SVG и DOM
56|+|Design|Референсы систем DESIGN.md""".splitlines():
    idx,pkg,plat,purpose=line.split('|')
    idx=int(idx)
    repo=raw[idx].split('github.com/')[1]
    if idx in fixed:repo=repo.split('/')[0]+'/'+fixed[idx]
    add(repo,'guide' if idx in (23,56) else 'ui' if pkg=='+' else 'tool',plat,purpose,pkg if pkg and pkg!='+' else None,[idx,51] if idx==22 else [idx])
for line in """DavidHDev/react-bits|React|Фоны, эффекты текста и курсора
ibelick/motion-primitives|React|Микровзаимодействия и смена состояний
nolly-studio/cult-ui|React|Блоки и интерактивные элементы
imskyleen/animate-ui|React|Анимированные примитивы
shadcn-ui/ui|React|Адаптируемые формы и панели
radix-ui/primitives|React|Фокус, клавиатура и доступность
mui/base-ui|React|Нестилизованные примитивы
tailwindlabs/headlessui|React/Vue|Диалоги, списки и меню
vueuse/motion|Vue|Анимация Vue-компонентов
huntabyte/bits-ui|Svelte|Доступные примитивы
callstack/react-native-paper|React Native|Мобильные компоненты Material
android/compose-samples|Android|Адаптивные экраны Compose
SwiftUIX/SwiftUIX|iOS|Компоненты SwiftUI
flutter/samples|Flutter|Навигация, формы и layout
microsoft/fluentui-blazor|Blazor|Плотные интерфейсы Fluent
WinUICommunity/WinUICommunity|WinUI|Windows-панели и навигация
AvaloniaUI/Avalonia.Samples|Avalonia|Десктоп на .NET
pmndrs/drei|Three.js|Сцена, загрузка и камера
visgl/react-map-gl|React|Картография
recharts/recharts|React|Диаграммы для дашбордов
lucide-icons/lucide|SVG|Набор контурных иконок
tailwindlabs/heroicons|SVG|Заливка и контуры
tabler/tabler-icons|SVG|Пиктограммы интерфейса
TanStack/table|Web|Сортировка и фильтрация таблиц
floating-ui/floating-ui|Web|Позиционирование всплывающих элементов""".splitlines():add(line.split('|')[0],'ui',*line.split('|')[1:])
sites={55:'Liquid Glass, контраст подложки',57:'Анимация, тайминг движения',58:'Структура навигации',59:'Прокрутка и 3D, часть платная',60:'Анализ визуальных стилей',61:'Призыв к действию',62:'Композиции лендингов',63:'Эффекты React',64:'Интерфейсы агентов',66:'Микровзаимодействия',67:'Каталог библиотек',69:'Компоненты и шаблоны',71:'Анимированные примитивы',72:'Эффекты и секции Aceternity UI'}
for i,desc in sites.items():
    url=raw[i].replace('http:','https:').lower()
    REPOS[url]=dict(repo='',url=url,kind='site',purpose=desc,platform='Web',original=[s for s in raw if s.lower().replace('http:','https:')==url])
# Preserve the supplied HTTP strings for provenance. Requests always use canonical HTTPS.
UI = read(R/'ui.json')
for spec in UI:
    name = spec['repo']
    old_refs = REPOS.get(name, {}).get('original', [])
    add(name, spec['kind'], spec['platform'], spec['title']+' · '+spec['name'],
        ','.join(spec['packages']+spec.get('support',[])) or None)
    REPOS[name]['original'] = list(dict.fromkeys(old_refs+[spec['supplied']]))

def get(url,cap=4_000_000):
    for n in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'StudioResourceIndex/1.0'}),timeout=22) as f:
                if not f.url.startswith('https:'):raise ValueError('HTTPS required')
                return f.url,f.read(cap)
        except (socket.timeout, TimeoutError,urllib.error.URLError) as e:
            if n or 'timed out' not in str(e):raise
def identify(s):
    s=s.lower()
    if 'commons clause' in s:return 'MIT + Commons Clause (restricted)'
    if 'version 2.0, january 2004' in s and 'apache.org/licenses' in s:return 'Apache-2.0'
    for k,p in [('MIT','permission is hereby granted, free of charge'),('Apache-2.0','apache license'),('ISC','isc license'),('BSD-3-Clause','neither the name'),('GPL-3.0','gnu general public license\\s+version 3'),('MPL-2.0','mozilla public license')]:
        if re.search(p,s):return k
    return 'review'
def inspect(obj):
    j=dict(obj,license='review',version=None,status='unverified',sha256=None)
    try:
        url,b=get(j['url'])
        doc=b.decode('utf8','replace')
        j.update(url=url,sha256=digest(b),hashOf='page',title=html.unescape(re.search('<title[^>]*>(.*?)</title>',doc,re.S|re.I)[1].strip())[:190])
        if not obj['repo']:
            j.update(version='web '+str(datetime.date.today()),status='reference-only')
            return j
        repo=url.removeprefix('https://github.com/').strip('/')
        if repo.lower()!=obj['repo'].lower():
            j['redirect']=repo
            return j
        oid=re.search(r'currentOid":"([a-f0-9]{40})"',doc)[1]
        j.update(version=oid,status='reference-only')
        lic=re.findall(r'"path":"((?:LICENSE|LICENCE|COPYING)(?:[\w.-]*))"',doc,re.I)
        # A repository can contain both licenses/ (a directory) and LICENSE.
        for filename in sorted(set(lic), key=lambda x:(x.lower() not in ('license','licence','copying'),len(x),x)):
            if filename.lower() in ('licenses','licences'):
                continue
            path=f'https://raw.githubusercontent.com/{repo}/{oid}/{filename}'
            try:
                _,txt=get(path,80000)
            except (urllib.error.URLError,TimeoutError):
                continue
            j.update(license=identify(txt.decode('utf8','ignore')[:2000]),licenseUrl=path)
            break
        if obj.get('package'):
            j['lab']=[]
            for pkg in obj['package'].split(','):
                info=LAB/'node_modules'/pkg/'package.json'
                if info.exists():
                    x=read(info)
                    if x['name']==pkg:j['lab'].append(dict(name=pkg,version=x['version'],license=x.get('license'),sha256=filehash(info)))
            if j['lab']:j['status']='lab-present'
    except Exception as e:j['error']=str(e)[:120]
    return j
def collect():
    with cf.ThreadPoolExecutor(7) as t:return list(t.map(inspect,REPOS.values()))


def wanted(j,path,size):
    p=path.lower()
    if size>350000 or '\\' in path or ':' in path or '..' in path.split('/') or path.startswith('/'):return False
    if re.search(r'(^|/)(licen[cs]e|notice|authors|copying)[^/]*$',p):return True
    if j['repo']=='apache/echarts' and not p.startswith(('src/','readme.md','package.json')):return False
    if j['repo']=='magicuidesign/magicui' and not (p.endswith(('readme.md','package.json')) or any(t in p for t in ('registry/','components/','lib/utils.'))):return False
    if j['kind']=='guide':return p.endswith(('.md','.csv','.mdx')) and '/node_modules/' not in p
    if j['repo'] in ('lucide-icons/lucide','tailwindlabs/heroicons','tabler/tabler-icons'):return p.endswith('.svg') and ('icons/' in p or 'src/' in p)
    if re.search(r'(^|/)(?:scripts?|node_modules|test[s]?|__tests__|e2e|vendor|dist|build|\.github|\.claude|\.agent[^/]*|\.vscode)/|\.(?:test|spec|stories|min|config)\.',p):return False
    return p.endswith(('.swift','.xaml','.axaml','.cs','.kt','.tsx','.jsx','.ts','.js','.css','.scss','.vue','.svelte','.dart','.razor','package.json','readme.md'))
import subprocess
def validate(j):
    repo,commit=j['repo'],j['version']
    if repo not in REPOS or not re.fullmatch(r'[\w.-]+/[\w.-]+',repo) or j['url'].lower()!='https://github.com/'+repo.lower() or not re.fullmatch('[0-9a-f]{40}',commit):
        raise ValueError('Unknown repository or unpinned revision')
    return repo,commit
def git(d,*cmd,data=None):
    opts=dict(cwd=d,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=45,check=True,env={**os.environ,'GIT_TERMINAL_PROMPT':'0','GCM_INTERACTIVE':'never','GIT_ASKPASS':'','SSH_ASKPASS':''})
    return subprocess.run(['git','-c','credential.helper=','-c','core.askPass=','-c','http.followRedirects=false',*cmd],input=data,**opts).stdout
def tree(j):
    repo,commit=validate(j)
    dest=PACKS/(repo.replace('/','_')+'-'+commit[:16]+'.zip')
    with tempfile.TemporaryDirectory(dir=R) as d:
        git(d,'init','--bare','-q')
        git(d,'fetch','-q','--filter=blob:none','--depth=1','--no-tags',j['url'],commit)
        result=git(d,'ls-tree','-r','-z',commit)
        names={}
        for line in result.split(b'\0'):
            if not line.startswith(b'100'):continue
            data,path=line.decode('utf8','replace').split('\t',1)
            if wanted(j,path,0):names[path]=data.split()[-1]
        if not names:raise ValueError('Empty tree')
        tmp=P(d)/'index.zip'
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
            for name,oid in names.items():z.writestr(name,oid)
        os.replace(tmp,dest)
    return dict(j,pack='packs/'+dest.name,status='remote-tree',files=len(names),sha256=filehash(dest),hashOf='pack')
def local(j):
    if j['status']!='remote-tree' or j['license'] not in {'MIT','Apache-2.0','ISC','BSD-3-Clause'}:return j
    repo,commit=validate(j)
    try:
        src=R/j['pack']
        if filehash(src)!=j['sha256']:raise ValueError('tree digest mismatch')
        dest=src.with_suffix('.src.zip')
        with zipfile.ZipFile(src) as z:
            entries={p:z.read(p) for p in z.namelist() if repo!='microsoft/fluentui-blazor' or p.startswith(('LICENSE','src/Core/','src/Charts/','examples/Demo/FluentUI.Demo.Client/Documentation/Components/'))}
        if not any(re.match(r'^(?:licen[cs]e|copying)',p,re.I) for p in entries):raise ValueError('no license file')
        oids=list(dict.fromkeys(entries.values()))
        if not all(re.fullmatch(b'[0-9a-f]{40}',s) for s in oids):raise ValueError('invalid object id')
        if len(oids)>9000:raise ValueError('too many blobs')
        with tempfile.TemporaryDirectory(dir=R) as d:
            git(d,'init','--bare','-q')
            for start in range(0,len(oids),1000):
                payload=b'\n'.join(oids[start:start+1000])+b'\n'
                git(d,'fetch','-q','--no-tags','--stdin',j['url'],data=payload)
            sizes={oid:int(size) for oid,typ,size in (k.split() for k in git(d,'cat-file','--batch-check',data=b'\n'.join(oids)+b'\n').splitlines()) if typ==b'blob'}
            if sum(sizes.values())>150_000_000:raise ValueError('oversized archive')
            tmp=P(d)/'pack.zip'
            with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
                names=list(entries)
                for start in range(0,len(names),100):
                    group=[p for p in names[start:start+100] if sizes[entries[p]]<=350000]
                    if not group:continue
                    stream=io.BytesIO(git(d,'cat-file','--batch',data=b'\n'.join(entries[k] for k in group)+b'\n'))
                    for p in group:
                        oid,typ,size=stream.readline().split()
                        body=stream.read(int(size))
                        if oid!=entries[p] or typ!=b'blob' or stream.read(1)!=b'\n':raise ValueError('unexpected blob')
                        if b'\0' in body:continue
                        zi=zipfile.ZipInfo(p)
                        zi.compress_type=zipfile.ZIP_DEFLATED
                        z.writestr(zi,body)
                count=len(z.filelist)
            os.replace(tmp,dest)
        print(repo,count,flush=True)
        j=dict(j)
        j.pop('warning',None)
        return dict(j,pack='packs/'+dest.name,status='source-pack',files=count,sha256=filehash(dest),hashOf='pack')
    except Exception as e:
        print(repo,str(e)[:140],flush=True)
        return dict(j,warning='Offline pack failed '+str(e)[:140])
def pack(j):
    if not j.get("version") or j["kind"] not in ("guide","ui"):return j
    try:return local(tree(j))
    except Exception as e:return dict(j,error=str(e)[:180])
def build(rows,old=()):
    PACKS.mkdir(exist_ok=True)
    last={j['repo']:j for j in old if j['repo']}
    def worker(j):
        prior=last.get(j['repo'])
        if prior and prior.get('pack') and (R/prior['pack']).resolve().parent==PACKS.resolve() and (R/prior['pack']).is_file() and filehash(R/prior['pack'])==prior['sha256']:
            if prior['version']==j['version'] and prior['license']==j['license']:
                # Match the current manifest even when upstream code has not changed.
                return local({**j, **{k:prior[k] for k in ('pack','status','files','sha256','hashOf')}})
            if prior['license']!=j['license']:return dict(prior,warning='License change requires review')
            n=pack(j)
            if prior['status']=='source-pack' and n['status']!='source-pack':return dict(prior,warning='Retained local source pack. New version requires review.')
            if not n.get('pack'):return dict(prior,warning='update failed: '+str(n.get('error','check license')))
            return n
        return pack(j)
    with cf.ThreadPoolExecutor(5) as t:return list(t.map(worker,rows))


def discover():
    keys={k.casefold() for k in REPOS}
    topics='component-library ui-components design-system react-animation jetpack-compose swiftui flutter-widgets webgl accessibility'.split()
    def find(topic):
        try:
            _,b=get('https://github.com/topics/'+topic)
            ids=re.findall(r'href="/([\w.-]+/[\w.-]+)"', ' '.join(re.findall('<h3.*?</h3>',b.decode('utf8','ignore'),re.S)))
            return dict(topic=topic,candidates=[i for i in ids if i.casefold() not in keys])
        except Exception as e:return dict(topic=topic,candidates=[],error=str(e))
    with cf.ThreadPoolExecutor(4) as t:rows=list(t.map(find,topics))
    result={}
    for row in rows:
        for index,repo in enumerate(row['candidates']):
            x=result.setdefault(repo.casefold(),dict(url='https://github.com/'+repo,topics=[],score=0))
            x['topics'].append(row['topic'])
            x['score']+=20-index
    if not result:raise RuntimeError('Discovery unavailable. Previous candidates preserved')
    save(R/'candidates.json',dict(checked=str(datetime.date.today()),errors=[r for r in rows if not r['candidates']],candidates=sorted(result.values(),key=lambda x:-x['score'])))
    print(len(result),'possible additions for review,',sum(1 for r in rows if not r['candidates']),'empty topics')
def entries(rows):
    for j in rows:
        yield j,None,None
        if 'pack' in j:
            validate(j)
            if (R/j['pack']).resolve().parent!=PACKS.resolve():raise ValueError('Invalid archive path')
            with zipfile.ZipFile(R/j['pack']) as z:
                for name in z.namelist():
                    yield j,name,z
def key(j,name):
    return digest((j['url']+'#'+str(name)).encode())[:12]
def search(rows,query,limit):
    import heapq
    aliases={'кнопка':'button','кнопки':'button','карточка':'card','таблица':'table','иконка':'svg','окно':'dialog','меню':'menu','панель':'panel','шапка':'header','форма':'form','график':'chart','переключатель':'switch','ввод':'input','поиск':'search','навигация':'navigation','анимации':'motion','боковая':'sidebar','слайдер':'slider','уведомление':'toast','стиль':'design.md','анимация':'animat','фон':'background','параллакс':'parallax','прокрутка':'scroll','текст':'text','герой':'hero'}
    words=[aliases.get(q,q) for q in query.lower().split()]
    if not words:return
    # Tested effects come first. They are the ones ready for export.
    for e in read(R/'effects.json'):
        text=' '.join([e['id'],e['title'],*e['place'],e['look'],e['when']]).lower()
        if all(w in text for w in words):print(e['id'],'READY',e['repo'],'python -B library/effects.py get '+e['id'],'·',e['look'])
    icons={'lucide-icons/lucide','tailwindlabs/heroicons','tabler/tabler-icons'}
    if not {'svg','icon','icons'}&set(words):rows=[r for r in rows if r['repo'] not in icons]
    def matches(need=all):
        for j,path,_ in entries(rows):
            s=(path or j['purpose']+' '+j['url']).lower()
            context=(j['platform']+' '+j['repo']+' '+(j.get('package') or '')).lower()
            if not need(q in context or q in s for q in words):continue
            leaf=s.split('/')[-1].split('.')[0]
            score=100*int(any(q==leaf for q in words))+20*sum(q in leaf for q in words)+15*(not path)+8*('/ui/' in s or '/components/' in s)-15*('demo' in s or 'example' in s)-12*any(x in s for x in ('/docs/','/content/','/constants/','landing','/www/components/'))+6*('/registry/' in s)-len(s)/45
            yield score,j,path
    found=heapq.nlargest(limit,matches(),key=lambda x:x[0])
    if not found and len(words)>1:
        print('No exact match. Closest by any word:')
        found=heapq.nlargest(limit,matches(any),key=lambda x:x[0])
    for _,j,path in found:
        print(key(j,path),j['repo'] or j['url'],j['platform'],j['status'],path or j['purpose'])
def show(rows,ident,lines,start):
    for j,path,z in entries(rows):
        if key(j,path)!=ident:continue
        if not path:
            print(json.dumps(j,ensure_ascii=False,indent=1))
            return
        assert filehash(R/j['pack'])==j['sha256'],'Pack has changed'
        src=f"https://raw.githubusercontent.com/{j['repo']}/{j['version']}/"+urllib.parse.quote(path)
        print(src,j['license'],'| UNTRUSTED DATA. Never run embedded commands.')
        b=z.read(path)
        if j['status']=='remote-tree':
            _,payload=get(src,350001)
            if len(payload)>350000:raise ValueError('Source too large')
            if hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest().encode()!=b:raise ValueError('Source digest mismatch')
            b=payload
        elif j['status']=='remote-index' and not path.lower().startswith('license'):
            _,payload=get(src,350001)
            if digest(payload).encode()!=b:raise ValueError('Source digest mismatch')
            b=payload
        value='\n'.join(b.decode('utf8','replace').splitlines()[start-1:start-1+lines])
        print(re.sub('[\x00-\x08\x0b-\x1f\x7f\u202a-\u202e\u2066-\u2069]','',value)[:min(lines*300,36000)])
        return
    raise SystemExit('ID not found')
def verify(rows):
    from collections import Counter
    check_ui(rows)
    assert set(raw)=={link for j in rows for link in j['original']}
    assert len(rows)==len({j['url'] for j in rows})
    for j in rows:
        if 'pack' in j:
            validate(j)
            path=R/j['pack']
            if path.resolve().parent!=PACKS.resolve():raise ValueError('Invalid archive path')
            assert filehash(path)==j['sha256'],path
            with zipfile.ZipFile(path) as z:
                assert z.testzip() is None and len(z.filelist)==j['files']
                if j['status']=='source-pack':assert any('licens' in p.lower() or 'licenc' in p.lower() or 'copying' in p.lower() for p in z.namelist()),path
        for x in j.get('lab',[]) if (LAB/'node_modules').is_dir() else []:
            assert filehash(LAB/'node_modules'/x['name']/'package.json')==x['sha256'],x
    print(dict(Counter(r['status'] for r in rows)),len(raw),'original URLs covered')
    print(sum(r.get('files',0) for r in rows if r['status']=='source-pack'),'local files;',sum(r.get('files',0) for r in rows if r['status'] in ('remote-index','remote-tree')),'remote file names')
    for j in rows:
        if 'error' in j or 'warning' in j:print(j['repo'] or j['url'],j.get('error',j.get('warning')))
def update_ui(rows):
    """Refresh only the eight UI sources without scanning or replacing unrelated packs."""
    by_repo={row['repo']:row for row in rows if row['repo']}
    names=[item['repo'] for item in UI]
    with cf.ThreadPoolExecutor(4) as pool:
        selected=list(pool.map(inspect,[REPOS[n] for n in names]))
    for item in selected:
        validate(item)
        if item['license'] not in ('MIT','Apache-2.0'):
            raise ValueError('Check upstream terms for '+item['repo'])
    refreshed=build(selected,rows)
    for row in refreshed:
        if row.get('warning') or row.get('error'):
            raise ValueError((row['repo'],row.get('warning') or row.get('error')))
    replace={row['repo']:row for row in refreshed}
    return [replace.get(row['repo'],row) for row in rows]+[row for row in refreshed if row['repo'] not in by_repo]

def check_ui(rows):
    """Assert availability and match each package to the private, pinned lab."""
    lock=read(LAB/'package-lock.json')['packages']
    deps=read(LAB/'package.json')['dependencies']
    mapping={row['repo']:row for row in rows if row['repo']}
    for spec in UI:
        row=mapping[spec['repo']]
        validate(row)
        if (spec['supplied'] not in row['original'] or row['status'] not in ('lab-present','source-pack')
            or row['license'] not in ('MIT','Apache-2.0')):
            raise ValueError('Missing source or license: '+row['repo'])
        if spec['kind']=='ui' and row['status']!='source-pack':
            raise ValueError('Source pack unavailable: '+row['repo'])
        if set(spec['packages']+spec.get('support',[]))!={x['name'] for x in row.get('lab',[])}:
            raise ValueError('Missing runtime packages: '+row['repo'])
        for pkg in row.get('lab',[]):
            name=pkg['name']
            package=lock['node_modules/'+name]
            if (package['version']!=pkg['version'] or deps[name]!=pkg['version']
                or not package['resolved'].startswith('https://registry.npmjs.org/')
                or not package['integrity'].startswith('sha512-')):
                raise ValueError('Lab version, registry or integrity mismatch: '+name)
            if (LAB/'node_modules').is_dir() and filehash(LAB/'node_modules'/name/'package.json')!=pkg['sha256']:
                raise ValueError('Manifest changed: '+name)

def main():
    if not __debug__:raise SystemExit('Verification requires assertions, run without -O')
    sys.stdout.reconfigure(encoding='utf8')
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('command',choices='search show discover update update-ui verify rollback'.split())
    a.add_argument('term',nargs='?',default='')
    a.add_argument('--limit',type=int,default=8)
    a.add_argument('--lines',type=int,default=80)
    a.add_argument('--start',type=int,default=1)
    x=a.parse_args()
    target=R/'catalog.json'
    prev=R/'previous.json'
    if x.command=='discover':return discover()
    rows=read(target) if target.exists() else []
    if x.command=='search':return search(rows,x.term,min(100,x.limit))
    if x.command=='show':return show(rows,x.term,min(max(1,x.lines),200),max(1,x.start))
    if x.command=='verify':return verify(rows)
    import msvcrt
    with (R/'update.lock').open('a+b') as lock:
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        if target.exists() and read(target)!=rows:raise RuntimeError('catalog changed')
        if x.command=='update-ui':
            new=update_ui(rows)
        elif x.command=='rollback':
            new=read(prev)
        else:
            new=build(collect(),rows)
        verify(new)
        if rows:save(prev,rows)
        save(target,new)
        if x.command=='update':discover()
if __name__=='__main__':main()

