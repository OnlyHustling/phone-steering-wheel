# Credits

The project itself is under the [PolyForm Noncommercial License 1.0.0](LICENSE). The parts below come from other people and keep their own licenses.

## Button icons (`page/icones.js`)

| Icon set | License | Link |
|---|---|---|
| Material Design Icons | Apache 2.0 | https://github.com/Templarian/MaterialDesign |
| Phosphor Icons | MIT | https://github.com/phosphor-icons/core |
| Tabler Icons | MIT | https://github.com/tabler/tabler-icons |
| MingCute | Apache 2.0 | https://github.com/Richard9394/MingCute |

Full license texts: [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0), [MIT](https://opensource.org/license/mit). Copyright stays with each icon set's authors.

The F1 wheel drawn on screen is our own work, under the project license.

## Python libraries

These are installed by `1_INSTALL.bat`; they are not copied into this repository.

| Library | License | Role |
|---|---|---|
| [websockets](https://github.com/python-websockets/websockets) | BSD-3 | web and WebSocket server |
| [vgamepad](https://github.com/yannbouteiller/vgamepad) | MIT | virtual Xbox 360 controller |
| [cryptography](https://github.com/pyca/cryptography) | Apache 2.0 / BSD | local HTTPS certificate |

## Driver

[ViGEmBus](https://github.com/nefarius/ViGEmBus) (Nefarius Software Solutions, BSD-3) creates the virtual controller on Windows. Its installer comes with vgamepad. Its author no longer develops it, but it still works on Windows 10 and 11.

## QR codes

`serveur/qr.py` follows ISO/IEC 18004, with the same placement order as the reference implementation by [Project Nayuki](https://www.nayuki.io/page/qr-code-generator-library) (MIT). The code is rewritten, not copied.

## README images

The images in `docs/images/` are made for this project from screenshots of the app. They are under the project license.
