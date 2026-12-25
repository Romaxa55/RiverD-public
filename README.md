[![RiverD](docs/img/cover.jpg)](https://riverd.pages.dev)

# <img src="docs/img/icon.png" width="56" align="center" alt=""> RiverD

Свободная езда по Майами-Бич 70-х: трафик, полиция с погонями, живые люди на улицах, машины мнутся, горят и взрываются. Одному или с друзьями по сети. Бесплатно.

**[Сайт](https://riverd.pages.dev)** · **[Скачать последнюю версию](../../releases/latest)**

| Система | Файл | Как поставить |
|---|---|---|
| Android 10+ (arm64) | `RiverD-android.apk` | Открыть файл на телефоне, разрешить установку из этого источника |
| Windows 10/11 (64 бита) | `RiverD-windows.zip` | Распаковать, запустить `RiverD.exe`. На предупреждение SmartScreen: «Подробнее» → «Выполнить в любом случае» |
| macOS | `RiverD-macos.zip` | Распаковать, запустить `RiverD.app`. Если macOS не даёт открыть: «Системные настройки» → «Конфиденциальность и безопасность» → «Всё равно открыть» |
| Linux (x86_64), Steam Deck | `RiverD-linux.zip` | Распаковать, запустить `RiverD.x86_64` |

Первый запуск дольше обычного: игра готовит город и графику. Для iPhone сборки здесь нет.

## Игра по сети

Один создаёт комнату и говорит код, остальные вводят этот код. Нужен интернет и **одинаковая версия игры у всех**.

## Управление

| | Клавиатура | Геймпад |
|---|---|---|
| Газ, тормоз, руль | WASD или стрелки | Курки, левый стик |
| Ручник | Пробел | A |
| Пробуксовка | Shift | X |
| Гудок | H | RB |
| Камера | C | Y |
| Пауза | Esc | Start |

На телефоне кнопки на экране.

## Как выглядит

Кадры из игры. Обложка сверху — рисунок нейросети по одному из них.

![Улица](docs/img/street.webp)
![Ocean Drive](docs/img/ocean-drive.webp)
![Перекрёсток](docs/img/corner.webp)

## Авторы и лицензии

Движок, модели, звуки, карты и их авторы — в [CREDITS.txt](CREDITS.txt), тот же список есть в самой игре. Музыка сделана в Suno, часть звуков и голоса — в ElevenLabs.

Это ранняя версия. Нашли ошибку — [напишите](../../issues) и укажите устройство.

---

Здесь лежат сборки игры и сайт (`docs/`, страницы собирает `python3 -I tools/build.py`). Кода игры здесь нет.

**In English.** RiverD is a free open-city driving game set in 1970s Miami Beach: traffic, police chases, crowds, crumpling cars, online rooms by code. Get it from [Releases](../../releases/latest). The interface is in Russian for now, English is on the way. [English page](https://riverd.pages.dev/en/).
