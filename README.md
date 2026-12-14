<p align="center"><img src="docs/images/hero_en.png" alt="Phone Steering Wheel: tilt your iPhone to steer" width="100%"></p>

<p align="center"><b>English</b> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <a href="README.it.md">Italiano</a> · <a href="README.pt.md">Português</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a></p>

# Phone Steering Wheel

Hold your iPhone like a steering wheel and tilt it to turn. Throttle, brake and buttons are on the screen.
Your PC thinks an **Xbox 360 controller** is plugged in, so it works in **BeamNG.drive**, **Euro Truck Simulator 2** and almost any driving game that accepts a controller.

- Free for personal use.
- No app to install on the phone. Everything runs in Safari.
- Everything stays at home, on your Wi-Fi. Nothing goes to the Internet.

<p align="center"><img src="docs/images/tilt_en.gif" alt="Tilting the phone turns the wheel" width="70%"></p>

## What you need

- A **Windows 10 or 11 PC**: the one you play on.
- An **iPhone**. Android should work too, but we have not tested it yet.
- The phone and the PC on the **same Wi-Fi**.
- **10 minutes**, once, for the setup.

## How it works

<p align="center"><img src="docs/images/how_it_works_en.png" alt="iPhone, Wi-Fi, PC, virtual Xbox 360 controller, game" width="100%"></p>

## 1. Install on the PC (once)

1. **Download.** At the top of this page, click the green **`<> Code`** button, then **Download ZIP**.
2. **Unzip.** Open your Downloads folder. Right-click **phone-steering-wheel-main.zip**, then **Extract All...**, then **Extract**. A folder opens.
3. **Install.** In that folder, double-click **`1_INSTALL.bat`**.
   - If Windows shows a blue screen saying "Windows protected your PC": click **More info**, then **Run anyway**. This is normal for a downloaded file.
   - A black window opens and does almost everything by itself. It installs Python if you do not have it, then the parts of the wheel. Wait, it can take a few minutes.
   - A **ViGEmBus Setup** window opens: this is the virtual controller. Click **Next**, tick **I accept**, then **Install**, then **Finish**.
   - Windows asks "Do you want to allow this app to make changes?" (sometimes twice): click **Yes** each time. One is for the virtual controller, the other for the firewall, so your phone can reach the PC.
   - At the end the window says **IT IS INSTALLED!** and asks if you want to start the wheel now. Press **Y** on the keyboard to start it now, or **N** for later.
4. A **Phone Steering Wheel** shortcut is now on your desktop. You will use it every time you play.

## 2. Set up the iPhone (once)

Start the wheel: double-click **Phone Steering Wheel** on the desktop. A black window opens: leave it open. Then your web browser shows a page with two QR codes.

<p align="center"><img src="docs/images/pc_page_en.png" alt="The PC page with two QR codes" width="80%"></p>

Open the iPhone **camera** and point it at code **1. First time only**. Tap the yellow link that appears, then follow these three steps:

<p align="center"><img src="docs/images/certificate_en.png" alt="The three certificate steps on the iPhone" width="100%"></p>

1. Tap **Allow** when Safari asks to download a profile.
2. Open **Settings**. At the very top, tap **Profile Downloaded**, then **Install** each time you are asked. The iPhone may ask for your passcode.
3. Go to **Settings > General > About > Certificate Trust Settings** (at the very bottom). Turn on **Phone Steering Wheel - local CA**, then tap **Continue**.

Why? The iPhone only gives the tilt sensor to secure pages. This certificate is made on **your** PC, for **your** wheel. It does nothing else.

**Tip (after your first drive):** with the wheel open in Safari, tap **Share**, then **Add to Home Screen**. You get a **Wheel** icon that opens full screen, like a real app.

## 3. Play (every time)

1. On the PC: double-click **Phone Steering Wheel** on the desktop. **Keep the black window open** while you play.
2. On the iPhone: the first time, scan code **2. Play**. After that you can use the **Wheel** icon.
3. Lock the screen rotation: swipe down from the top-right corner of the iPhone (or up from the bottom if your iPhone has a round Home button), then tap the **padlock with an arrow** so it turns red.
4. Hold the phone **sideways**, like a real wheel, and tap **Start**. If the iPhone asks for access to motion, tap **Allow**.
5. Hold the phone straight in front of you. **Put 2 fingers on the drawn wheel** to center it.
6. Start your game. The very first time, set it up first (see "Set up the game" below).

### The controls

<p align="center"><img src="docs/images/controls_en.png" alt="The controls on the screen" width="100%"></p>

You can press throttle and brake at the same time.

Each game has its own buttons. Change the game with the settings button (top right). Above is the BeamNG.drive screen; this is the Euro Truck Simulator 2 screen:

<p align="center"><img src="docs/images/ets2_en.png" alt="The Euro Truck Simulator 2 screen" width="80%"></p>

## Set up the game (once per game)

> This part is a bit more technical. Ask someone to help if you get stuck.

The game sees an Xbox 360 controller:

- **Steering**: left stick, horizontal axis.
- **Throttle**: right trigger (RT). **Brake**: left trigger (LT).
- **Buttons**: each button on the screen is a controller button. In the game's controls menu, click an action, then press the button on the phone.

**BeamNG.drive**: Options > Controls. The controller is detected by itself. In *Filters*, choose direct filtering for the controller, without gamepad smoothing, or BeamNG slows the steering down. Deadzone: 0.

**Euro Truck Simulator 2**: Options > Controls. Map steering, throttle and brake to the controller. Set **non-linearity between 0 and 10 %** and the deadzone to 0. Then map the buttons: gears, park brake, indicators, hazards, lights, horn, engine, retarder, wipers.

## Settings (button at the top right)

| Setting | What it changes |
|---|---|
| Game | BeamNG or ETS2: changes the buttons and the starting values |
| Steering angle for full lock | Smaller = the steering reacts faster |
| Center deadzone | A small zone in the center where nothing moves |
| Curve | 1 = linear. Higher = softer in the center, more precise on the highway |
| Smoothing | Higher = smoother, but a little slower |
| Invert steering | If it turns the wrong way |
| Flip screen | If the picture is upside down |
| Recenter | Same as 2 fingers on the wheel |
| Game defaults | Puts back the starting values of the chosen game |

## If it does not work

| What you see | What to do |
|---|---|
| Red dot, "Disconnected" | Check that the black window is open on the PC and that the phone is on the **same Wi-Fi** |
| Still red | The firewall is blocking it. Run **`1_INSTALL.bat`** again and click **Yes** when Windows asks |
| Safari says "This Connection Is Not Private" | The certificate is not installed or not turned on: do "Set up the iPhone" again |
| "No sensor data" | Fully close Safari (swipe it up), open it again and tap **Allow** |
| "Hold the phone a bit more upright" | The phone is too flat: tilt it a little towards you |
| The car pulls to one side | Put 2 fingers on the drawn wheel to recenter it |
| It stutters | Move closer to the router, or put the PC on 5 GHz Wi-Fi |
| The black window stops with an error ("10048", "address already in use") | The wheel is already open in another black window: close them all, then start again |
| "Virtual controller missing" on the PC page, or "ViGEmBus driver missing" on the phone | Run **`1_INSTALL.bat`** again and make sure you click **Install** in ViGEmBus Setup |
| You moved the wheel folder | Run **`1_INSTALL.bat`** again from its new place |
| The Wheel icon stopped working | The PC's address changed (router restarted). Scan code **2. Play** again and make the icon again |

**Safety:** if the phone disconnects for more than a third of a second, the PC releases the pedals and centers the steering.

**Network:** any device on your Wi-Fi can open the wheel page while the black window is open. Use it at home, not on public Wi-Fi, and close the black window when you are done.

## Uninstall

1. Delete the wheel folder and the desktop shortcut.
2. Windows > Settings > Apps: uninstall **ViGEmBus**.
3. iPhone > Settings > General > VPN & Device Management: remove the **Phone Steering Wheel** profile.
4. Firewall (optional): type `firewall` in the Start menu > Advanced settings > Inbound Rules > delete **Phone Steering Wheel**.

## For the curious

- `serveur/volant.py`: the PC server (Python, websockets, vgamepad). It serves the wheel page over HTTPS on port 8443, plus a setup page over HTTP on port 8080.
- `page/`: the phone page (HTML, CSS, JavaScript, no library). It speaks 10 languages and picks the phone's language (English if the phone's language is not one of them).
- `profils/*.json`: the buttons of each game. **To add a game**, copy `beamng.json`, change the name and the buttons, then restart the wheel.
- `serveur/qr.py`: a small QR code generator with no dependency.

Ideas and bug reports are welcome in the **Issues** tab. If you like the project, a star helps.

## License

**Free for personal and other non-commercial use**, under the [PolyForm Noncommercial License 1.0.0](LICENSE). You can use it, change it and share it, as long as it is not for money.

**Commercial use needs a paid license.** This includes selling it, putting it in a paid product, or using it in a business. Open an issue titled **Commercial license** and we will get back to you.

This is "source-available", not OSI open source. The icons and libraries keep their own licenses: see [CREDITS.md](CREDITS.md).
