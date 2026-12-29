# ST Mancho

Дизайн-скилл для **Claude Code** и **Codex**. Создаёт интерфейсы, дорабатывает существующие экраны и проверяет вёрстку. Внутри — правила Studio, исходники Liquid Glass и три примера, которые открываются без сервера.

**Тоҷикӣ** · Барои насб як фармони системаи худро иҷро кунед. Баъд дар лоиҳа чати нав кушоед ва `/st-mancho` ё `$st-mancho` нависед.

## 1. Установите одной командой

Нужны Git, Python 3.10+ и хотя бы один клиент. Откройте терминал от обычного пользователя. Выберите **одну** строку для своей системы.

**Windows · PowerShell** — папка `D:\desing-mancho`. Если диска D нет, установщик использует домашнюю папку.

```powershell
$p = if (Test-Path 'D:\') { 'D:\desing-mancho' } else { "$HOME\desing-mancho" }; git clone https://github.com/mans-dev1/skils-desing_mancho.git "$p"; if ($LASTEXITCODE -eq 0) { python -B "$p\install.py" }
```

**MacBook · Terminal** — папка `~/desing-mancho`.

```bash
git clone https://github.com/mans-dev1/skils-desing_mancho.git "$HOME/desing-mancho" && python3 -B "$HOME/desing-mancho/install.py"
```

[Скачать ZIP без Git](https://github.com/mans-dev1/skils-desing_mancho/archive/refs/heads/main.zip) · Распакуйте в постоянную папку, откройте в ней терминал и выполните `python -B install.py` или `python3 -B install.py` на Mac.

Увидите `Codex OK` и `Claude Code OK`. Две ссылки ведут к одной папке навыка. Оставьте её на месте. Установщик не меняет настройки клиентов, не загружает пакеты npm и не перезаписывает чужие навыки.

## 2. Откройте проект и начните новый чат

**Claude Code**

```text
/st-mancho улучши корзину. Сохрани цены и поведение. Проверь экран на 390 px.
```

**Codex**

```text
$st-mancho создай страницу товара. Используй Liquid Glass для выбора варианта. Без рекламных фраз.
```

**Санҷиш бе тағйир додани код**

```text
$st-mancho санҷ [14] саҳифаи пардохтро дар телефон. Танҳо мушкилотро навис.
```

Без описания — полный редизайн открытого интерфейса. Для списка режимов напишите `/st-mancho меню` или `$st-mancho меню`. Можно открыть [st-mancho/menu.html](st-mancho/menu.html) из скачанной папки, выбрать режим и скопировать готовую команду.

## 3. Посмотрите примеры

Откройте нужный `index.html` **локально**. В примерах вымышленные данные, без реальных платежей и отправки на сервер.

[**Лист**](st-mancho/examples/mobile/index.html) · Выберите вес чая, проверьте сумму и очистите корзину.

![Карточка горного улуна с выбором веса](docs/tea.png)

[**Радар**](st-mancho/examples/dashboard/index.html) · Отфильтруйте вылеты по статусу. Фильтр сохраняется в адресной строке.

![Табло вылетов с фильтрами и номерами выходов](docs/dashboard.png)

[**Манзара**](st-mancho/examples/glass/index.html) · Переключите свет на постере «Сарез» и скачайте SVG. Вкладки и кнопка используют Liquid Glass.

![Постер Сарез с выбором времени суток и скачиванием SVG](docs/glass.png)

## Что внутри

| Задача | Файлы |
|---|---|
| Создание, редизайн, точечная правка, анимация, ускорение и аудит | [10 режимов](st-mancho/workflow.md) · [25 тем](st-mancho/library/topics.json) |
| Сетка, отступы, типографика и короткие подписи | [Правила](st-mancho/references/spacing-copy.md) · [Frontend](st-mancho/references/frontend.md) |
| Подбор элементов, адаптация и проверка | [9 групп UI](st-mancho/library/ui.json) · [90 ссылок на источники](st-mancho/library/catalog.json) |
| Стеклянные кнопки, вкладки, меню, слайдеры, поиск и диалоги | [Исходники React 19](st-mancho/components/liquid-glass) · [Подключение](st-mancho/references/liquid-glass.md) · [API](st-mancho/references/glass/components.md) |
| Снимки отдельных файлов и возврат версии | [Инструкция](st-mancho/versions/README.md) |

Каталог содержит ссылки и правила выбора. Готовый код Liquid Glass включён в пакет. Для переноса этих React-компонентов в приложение нужны Tailwind CSS 4 и совместимые пакеты UI SDK. Сам навык работает и в проектах с другим стеком.

## Проверка, обновление и отключение

В терминале откройте папку `desing-mancho`. На Mac замените `python` на `python3`.

| Действие | Команда |
|---|---|
| Проверить обе ссылки и маршрутизатор | `python -B install.py check` |
| Показать режимы без запуска модели | `python -B st-mancho/studio.py menu` |
| Проверить выбор Liquid Glass | `python -B st-mancho/studio.py route improve --ui 44` |
| Обновить чистую Git-копию | `git pull --ff-only` и затем `python -B install.py check` |
| Восстановить отсутствующую ссылку | `python -B install.py` |
| Убрать только ссылки на эту копию | `python -B install.py remove` |

Если команда не появилась, откройте новую сессию клиента. Сверьте пути с выводом `check`. По умолчанию это [`~/.agents/skills/st-mancho`](https://developers.openai.com/codex/skills/) и [`~/.claude/skills/st-mancho`](https://code.claude.com/docs/en/skills). Для Claude Code учитывается `CLAUDE_CONFIG_DIR`. Если папка занята, проверьте её содержимое и источник. Другой навык установщик не тронет.

[Проверки пакета](.github/workflows/verify.yml) · [Сборка примеров и лицензии](docs/sources.md) · [Liquid Glass от Bilal Abdullah Gürşen](https://github.com/bilalgursen/liquid-glass)
