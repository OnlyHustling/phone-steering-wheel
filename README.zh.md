<p align="center"><img src="docs/images/hero_en.png" alt="Phone Steering Wheel：倾斜 iPhone 就能转向" width="100%"></p>

<p align="center"><a href="README.md">English</a> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <a href="README.it.md">Italiano</a> · <a href="README.pt.md">Português</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <b>中文</b> · <a href="README.ja.md">日本語</a></p>

# Phone Steering Wheel

像握方向盘一样拿着你的 iPhone，倾斜它就能转弯。油门、刹车和按钮都在屏幕上。
你的电脑会以为插着一个 **Xbox 360 手柄**。所以它能在 **BeamNG.drive**、**Euro Truck Simulator 2** 和几乎所有支持手柄的驾驶游戏里使用。

- 个人使用免费。
- 手机上不用安装任何 App。一切都在 Safari 里运行。
- 一切都留在家里，在你的 Wi-Fi 上。什么都不会发到互联网。

<p align="center"><img src="docs/images/tilt_en.gif" alt="倾斜手机，方向盘就会转动" width="70%"></p>

## 你需要什么

- 一台 **Windows 10 或 11 电脑**：就是你玩游戏的那台。
- 一部 **iPhone**。安卓手机应该也可以，但我们还没试过。
- 手机和电脑连在**同一个 Wi-Fi** 上。
- **10 分钟**，只要设置一次。

## 它是怎么工作的

<p align="center"><img src="docs/images/how_it_works_en.png" alt="iPhone、Wi-Fi、电脑、虚拟 Xbox 360 手柄、游戏" width="100%"></p>

## 1. 在电脑上安装（只要一次）

1. **下载。** 在这个页面的最上面，点绿色的 **`<> Code`** 按钮，然后点 **Download ZIP**。
2. **解压。** 打开“下载”文件夹。右键点 **phone-steering-wheel-main.zip**，选“全部提取...”，再点“提取”。一个文件夹会打开。
3. **安装。** 在那个文件夹里，双击 **`1_INSTALL.bat`**。
   - 如果 Windows 弹出一个蓝色画面，写着 "Windows protected your PC"（Windows 已保护你的电脑）：点“更多信息”，再点“仍要运行”。下载来的文件都会这样，很正常。
   - 一个黑色窗口会打开，它几乎什么都自己做。如果你没有 Python，它会先装 Python，再装方向盘的各个部分。请等一等，可能要几分钟。
   - 一个叫 **ViGEmBus Setup** 的窗口会打开：这是虚拟手柄。点 **Next**，勾选 **I accept**，再点 **Install**，最后点 **Finish**。
   - Windows 会问“你要允许此应用对你的设备进行更改吗？”（有时会问两次）：每次都点“是”。一次是为了虚拟手柄，另一次是为了防火墙，这样你的手机才能连到电脑。
   - 最后窗口会显示 **IT IS INSTALLED!**（安装好了！），并问你现在要不要启动方向盘。按键盘上的 **Y** 现在启动，按 **N** 以后再启动。
4. 现在你的桌面上有一个 **Phone Steering Wheel** 快捷方式。以后每次玩游戏都用它。

## 2. 设置 iPhone（只要一次）

启动方向盘：双击桌面上的 **Phone Steering Wheel**。一个黑色窗口会打开：别关它。然后你的浏览器会显示一个页面，上面有两个二维码。

<p align="center"><img src="docs/images/pc_page_en.png" alt="有两个二维码的电脑页面" width="80%"></p>

打开 iPhone 的**相机**，对准二维码 **1. First time only**。点一下出现的黄色链接，然后做这三步：

<p align="center"><img src="docs/images/certificate_en.png" alt="iPhone 上的三个证书步骤" width="100%"></p>

1. 当 Safari 问你要不要下载描述文件时，点**允许**。
2. 打开**设置**。在最上面，点**已下载描述文件**，然后每次被问到时都点**安装**。iPhone 可能会要你输入锁屏密码。
3. 进入**设置 > 通用 > 关于本机 > 证书信任设置**（在最底部）。打开 **Phone Steering Wheel - local CA**，然后点**继续**。

为什么要这样做？iPhone 只会把倾斜传感器的数据给安全的网页。这个证书是在**你的**电脑上，为**你的**方向盘做的。它不做别的事。

**小提示（第一次开车之后）：** 在 Safari 里打开方向盘，点**分享**，再点**添加到主屏幕**。你会得到一个 **Wheel** 图标，它会像真正的 App 一样全屏打开。

## 3. 开玩（每次）

1. 在电脑上：双击桌面上的 **Phone Steering Wheel**。玩的时候，**黑色窗口要一直开着**。
2. 在 iPhone 上：第一次，扫二维码 **2. Play**。以后你可以用 **Wheel** 图标。
3. 锁定屏幕旋转：从 iPhone 的右上角往下滑（如果你的 iPhone 有圆形的主屏幕按钮，就从底部往上滑），然后点**带箭头的锁**，让它变成红色。
4. 像拿真正的方向盘一样，把手机**横过来**拿着，然后点 **Start**。如果 iPhone 问你要不要允许使用运动数据，点**允许**。
5. 把手机端正地拿在面前。**把 2 根手指放在画出来的方向盘上**，让它回到中间。
6. 启动你的游戏。第一次要先设置游戏（看下面的“设置游戏”）。

### 操作方法

<p align="center"><img src="docs/images/controls_en.png" alt="屏幕上的操作按钮" width="100%"></p>

你可以同时踩油门和刹车。

每个游戏都有自己的按钮。用右上角的设置按钮来换游戏。上面是 BeamNG.drive 的画面；这是 Euro Truck Simulator 2 的画面：

<p align="center"><img src="docs/images/ets2_en.png" alt="Euro Truck Simulator 2 的画面" width="80%"></p>

## 设置游戏（每个游戏一次）

> 这部分有点技术性。卡住的话，请找人帮忙。

游戏会把它当成一个 Xbox 360 手柄：

- **转向**：左摇杆，水平方向。
- **油门**：右扳机键（RT）。**刹车**：左扳机键（LT）。
- **按钮**：屏幕上的每个按钮都是手柄上的一个按钮。在游戏的控制菜单里，先点一个动作，再按手机上的按钮。

**BeamNG.drive**：Options > Controls。手柄会被自动认出来。在 *Filters* 里，给手柄选直接过滤，不要手柄平滑（gamepad smoothing），否则 BeamNG 会让转向变慢。死区（Deadzone）：0。

**Euro Truck Simulator 2**：Options > Controls。把转向、油门和刹车设置成手柄的对应操作。把**非线性（non-linearity）设在 0 到 10 % 之间**，死区设为 0。然后设置按钮：档位、驻车制动、转向灯、双闪、车灯、喇叭、发动机、缓速器（retarder）、雨刷。

## 设置（右上角的按钮）

| 设置 | 它改变什么 |
|---|---|
| 游戏（Game） | BeamNG 或 ETS2：改变按钮和初始值 |
| 打满方向的转向角度 | 越小 = 转向反应越快 |
| 中心死区 | 中间的一小块区域，在这里什么都不会动 |
| 曲线（Curve） | 1 = 线性。越大 = 中间越柔和，高速公路上更精准 |
| 平滑（Smoothing） | 越大 = 越顺滑，但会慢一点点 |
| 反转转向 | 如果它转错了方向 |
| 翻转屏幕 | 如果画面是倒的 |
| 回正（Recenter） | 和用 2 根手指按方向盘一样 |
| 游戏默认值 | 恢复所选游戏的初始值 |

## 如果不能用

| 你看到的 | 怎么做 |
|---|---|
| 红点，“已断开连接” | 检查电脑上的黑色窗口是不是开着，手机是不是在**同一个 Wi-Fi** 上 |
| 还是红的 | 防火墙挡住了。再运行一次 **`1_INSTALL.bat`**，Windows 问你的时候点“是” |
| Safari 说“此连接不是私密连接” | 证书没有安装或没有打开：再做一遍“设置 iPhone” |
| “没有传感器数据” | 把 Safari 完全关掉（向上滑掉它），再打开，然后点**允许** |
| “请把手机再竖直一点” | 手机放得太平了：把它朝自己稍微倾斜一点 |
| 车一直往一边偏 | 把 2 根手指放在画出来的方向盘上，让它回正 |
| 画面一卡一卡的 | 靠近路由器一点，或者让电脑连 5 GHz 的 Wi-Fi |
| 黑色窗口报错后停了（“10048”，“address already in use”） | 方向盘已经在另一个黑色窗口里开着了：把它们全部关掉，再重新启动 |
| 黑色窗口里显示 "Virtual Xbox 360 controller: MISSING"（缺少虚拟 Xbox 360 手柄），或手机上显示“缺少 ViGEmBus 驱动” | 再运行一次 **`1_INSTALL.bat`**，并确认你在 ViGEmBus Setup 里点了 **Install** |
| 你移动了方向盘的文件夹 | 在它的新位置再运行一次 **`1_INSTALL.bat`** |
| Wheel 图标不能用了 | 电脑的地址变了（路由器重启过）。再扫一次二维码 **2. Play**，重新做一个图标 |

**安全：** 如果手机断线超过三分之一秒，电脑会松开踏板，并让方向回正。

**网络：** 只要黑色窗口开着，你 Wi-Fi 上的任何设备都能打开方向盘页面。请在家里用，不要在公共 Wi-Fi 上用，用完就把黑色窗口关掉。

## 卸载

1. 删除方向盘文件夹和桌面快捷方式。
2. Windows > 设置 > 应用：卸载 **ViGEmBus**。
3. iPhone > 设置 > 通用 > VPN 与设备管理：删除 **Phone Steering Wheel** 描述文件。
4. 防火墙（可选）：在开始菜单里输入 `firewall` > 高级设置 > 入站规则 > 删除 **Phone Steering Wheel**。

## 给好奇的人

- `serveur/volant.py`：电脑上的服务器（Python、websockets、vgamepad）。它用 HTTPS 在 8443 端口提供方向盘页面，另外用 HTTP 在 8080 端口提供一个设置页面。
- `page/`：手机上的页面（HTML、CSS、JavaScript，没有用任何库）。默认是英文，手机用其他语言时会显示对应的语言（如果有的话）。
- `profils/*.json`：每个游戏的按钮。**想添加游戏**，就复制 `beamng.json`，改名字和按钮，再重新启动方向盘。
- `serveur/qr.py`：一个不依赖其他库的小型二维码生成器。

欢迎在 **Issues** 标签页里提想法和报告问题。如果你喜欢这个项目，点个 Star 就是帮忙。

## 许可证

**个人使用和其他非商业使用免费**，遵循 [PolyForm Noncommercial License 1.0.0](LICENSE)。你可以使用、修改和分享它，只要不是为了赚钱。

**商业使用需要付费许可证。** 这包括出售它、把它放进收费产品，或者在公司里使用。请开一个标题为 **Commercial license** 的 issue，我们会回复你。

这是“源码可用”（source-available），不是 OSI 定义的开源。图标和库保留它们各自的许可证：请看 [CREDITS.md](CREDITS.md)。

只有 LICENSE 的英文文本具有法律效力。这个译文只是为了帮助理解。
