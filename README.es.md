<p align="center"><img src="docs/images/hero_en.png" alt="Phone Steering Wheel: inclina tu iPhone para girar" width="100%"></p>

<p align="center"><a href="README.md">English</a> · <a href="README.fr.md">Français</a> · <b>Español</b> · <a href="README.it.md">Italiano</a> · <a href="README.pt.md">Português</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a></p>

# Phone Steering Wheel

Sujeta tu iPhone como un volante e inclínalo para girar. El acelerador, el freno y los botones están en la pantalla.
Tu PC cree que hay un **mando de Xbox 360** conectado. Por eso funciona en **BeamNG.drive**, **Euro Truck Simulator 2** y casi todos los juegos de coches que aceptan un mando.

- Gratis para uso personal.
- No hay que instalar ninguna app en el teléfono. Todo funciona en Safari.
- Todo se queda en casa, en tu Wi-Fi. Nada sale a Internet.

<p align="center"><img src="docs/images/tilt_en.gif" alt="Al inclinar el teléfono, el volante gira" width="70%"></p>

## Lo que necesitas

- Un **PC con Windows 10 u 11**: el PC donde juegas.
- Un **iPhone**. Android también debería funcionar, pero todavía no lo hemos probado.
- El teléfono y el PC en el **mismo Wi-Fi**.
- **10 minutos**, una sola vez, para la instalación.

## Cómo funciona

<p align="center"><img src="docs/images/how_it_works_en.png" alt="iPhone, Wi-Fi, PC, mando virtual de Xbox 360, juego" width="100%"></p>

## 1. Instalar en el PC (una sola vez)

1. **Descarga.** Arriba de esta página, haz clic en el botón verde **`<> Code`** y luego en **Download ZIP**.
2. **Descomprime.** Abre tu carpeta de Descargas. Haz clic derecho en **phone-steering-wheel-main.zip**, luego en **Extraer todo...** y en **Extraer**. Se abre una carpeta.
3. **Instala.** En esa carpeta, haz doble clic en **`1_INSTALL.bat`**.
   - Si Windows muestra una pantalla azul que dice "Windows protegió su PC": haz clic en **Más información** y luego en **Ejecutar de todas formas**. Es normal con un archivo descargado.
   - Se abre una ventana negra que hace casi todo sola. Instala Python si no lo tienes y luego las piezas del volante. Espera, puede tardar unos minutos.
   - Se abre una ventana **ViGEmBus Setup**: es el mando virtual. Haz clic en **Next**, marca **I accept**, luego **Install** y por último **Finish**.
   - Windows pregunta "¿Quieres permitir que esta aplicación haga cambios en el dispositivo?" (a veces dos veces): haz clic en **Sí** cada vez. Una vez es para el mando virtual y la otra para el firewall, para que tu teléfono pueda llegar al PC.
   - Al final, la ventana dice **IT IS INSTALLED!** (¡ESTÁ INSTALADO!) y pregunta si quieres iniciar el volante ahora. Pulsa **Y** (Y = sí) en el teclado para iniciarlo ya, o **N** (N = no) para más tarde.
4. Ahora hay un acceso directo **Phone Steering Wheel** en tu escritorio. Lo usarás cada vez que juegues.

## 2. Preparar el iPhone (una sola vez)

Inicia el volante: haz doble clic en **Phone Steering Wheel** en el escritorio. Se abre una ventana negra: déjala abierta. Después, tu navegador muestra una página con dos códigos QR.

<p align="center"><img src="docs/images/pc_page_en.png" alt="La página del PC con dos códigos QR" width="80%"></p>

Abre la **cámara** del iPhone y apunta al código **1. First time only** (solo la primera vez). Toca el enlace amarillo que aparece y sigue estos tres pasos:

<p align="center"><img src="docs/images/certificate_en.png" alt="Los tres pasos del certificado en el iPhone" width="100%"></p>

1. Toca **Permitir** cuando Safari pregunte si quieres descargar un perfil.
2. Abre **Ajustes**. Arriba del todo, toca **Perfil descargado** y luego **Instalar** cada vez que te lo pidan. Puede que el iPhone te pida tu código.
3. Ve a **Ajustes > General > Información > Ajustes de confianza de certificados** (abajo del todo). Activa **Phone Steering Wheel - local CA** y toca **Continuar**.

¿Por qué? El iPhone solo da el sensor de inclinación a las páginas seguras. Este certificado se crea en **tu** PC, para **tu** volante. No sirve para nada más.

**Consejo (después de tu primera partida):** con el volante abierto en Safari, toca **Compartir** y luego **Añadir a pantalla de inicio**. Tendrás un icono **Volante** que se abre a pantalla completa, como una app de verdad.

## 3. Jugar (cada vez)

1. En el PC: haz doble clic en **Phone Steering Wheel** en el escritorio. **Deja la ventana negra abierta** mientras juegas.
2. En el iPhone: la primera vez, escanea el código **2. Play** (jugar). Después puedes usar el icono **Volante**.
3. Bloquea la rotación de la pantalla: desliza el dedo hacia abajo desde la esquina superior derecha del iPhone (o hacia arriba desde abajo si tu iPhone tiene un botón Inicio redondo) y toca el **candado con una flecha** para que se ponga rojo.
4. Sujeta el teléfono **de lado**, como un volante de verdad, y toca **Iniciar**. Si el iPhone pide acceso al movimiento, toca **Permitir**.
5. Sujeta el teléfono recto frente a ti. **Pon 2 dedos sobre el volante dibujado** para centrarlo.
6. Inicia tu juego. La primerísima vez, configúralo antes (mira "Configurar el juego" más abajo).

### Los controles

<p align="center"><img src="docs/images/controls_en.png" alt="Los controles en la pantalla" width="100%"></p>

Puedes pisar el acelerador y el freno a la vez.

Cada juego tiene sus propios botones. Cambia de juego con el botón de ajustes (arriba a la derecha). Arriba está la pantalla de BeamNG.drive; esta es la pantalla de Euro Truck Simulator 2:

<p align="center"><img src="docs/images/ets2_en.png" alt="La pantalla de Euro Truck Simulator 2" width="80%"></p>

## Configurar el juego (una vez por juego)

> Esta parte es un poco más técnica. Pide ayuda a alguien si te atascas.

El juego ve un mando de Xbox 360:

- **Dirección**: stick izquierdo, eje horizontal.
- **Acelerador**: gatillo derecho (RT). **Freno**: gatillo izquierdo (LT).
- **Botones**: cada botón de la pantalla es un botón del mando. En el menú de controles del juego, haz clic en una acción y luego pulsa el botón en el teléfono.

**BeamNG.drive**: Options > Controls. El mando se detecta solo. En *Filters*, elige el filtrado directo para el mando, sin suavizado de mando, o BeamNG hará la dirección más lenta. Zona muerta: 0.

**Euro Truck Simulator 2**: Options > Controls. Asigna la dirección, el acelerador y el freno al mando. Pon la **no linealidad entre 0 y 10 %** y la zona muerta en 0. Después asigna los botones: marchas, freno de mano, intermitentes, luces de emergencia, luces, claxon, motor, retarder, limpiaparabrisas.

## Ajustes (botón de arriba a la derecha)

| Ajuste | Qué cambia |
|---|---|
| Juego | BeamNG o ETS2: cambia los botones y los valores de inicio |
| Ángulo de giro para el tope | Más pequeño = la dirección reacciona más rápido |
| Zona muerta central | Una zona pequeña en el centro donde no se mueve nada |
| Curva | 1 = lineal. Más alto = más suave en el centro, más preciso en la autopista |
| Suavizado | Más alto = más suave, pero un poco más lento |
| Invertir dirección | Si gira al revés |
| Girar pantalla | Si la imagen está boca abajo |
| Recentrar | Igual que poner 2 dedos sobre el volante |
| Valores del juego | Vuelve a poner los valores de inicio del juego elegido |

## Si no funciona

| Lo que ves | Lo que debes hacer |
|---|---|
| Punto rojo, "Desconectado" | Comprueba que la ventana negra está abierta en el PC y que el teléfono está en el **mismo Wi-Fi** |
| Sigue en rojo | El firewall lo bloquea. Ejecuta **`1_INSTALL.bat`** otra vez y haz clic en **Sí** cuando Windows pregunte |
| Safari dice "Esta conexión no es privada" | El certificado no está instalado o no está activado: repite "Preparar el iPhone" |
| "Sin datos del sensor" | Cierra Safari del todo (deslízalo hacia arriba), ábrelo otra vez y toca **Permitir** |
| "Sujeta el teléfono un poco más recto" | El teléfono está demasiado plano: inclínalo un poco hacia ti |
| El coche se va hacia un lado | Pon 2 dedos sobre el volante dibujado para recentrarlo |
| Va a tirones | Acércate al router, o pon el PC en el Wi-Fi de 5 GHz |
| La ventana negra se detiene con un error ("10048", "address already in use") | El volante ya está abierto en otra ventana negra: ciérralas todas y empieza otra vez |
| "Virtual Xbox 360 controller: MISSING" (mando virtual de Xbox 360: FALTA) en la ventana negra, o "Falta el controlador de ViGEmBus" en el teléfono | Ejecuta **`1_INSTALL.bat`** otra vez y asegúrate de hacer clic en **Install** en ViGEmBus Setup |
| Has movido la carpeta del volante | Ejecuta **`1_INSTALL.bat`** otra vez desde su nuevo sitio |
| El icono Volante ya no funciona | La dirección del PC ha cambiado (se reinició el router). Escanea otra vez el código **2. Play** y vuelve a crear el icono |

**Seguridad:** si el teléfono se desconecta durante más de un tercio de segundo, el PC suelta los pedales y centra la dirección.

**Red:** cualquier dispositivo de tu Wi-Fi puede abrir la página del volante mientras la ventana negra está abierta. Úsalo en casa, no en un Wi-Fi público, y cierra la ventana negra cuando termines.

## Desinstalar

1. Borra la carpeta del volante y el acceso directo del escritorio.
2. Windows > Configuración > Aplicaciones: desinstala **ViGEmBus**.
3. iPhone > Ajustes > General > VPN y gestión de dispositivos: quita el perfil **Phone Steering Wheel**.
4. Firewall (opcional): escribe `firewall` en el menú Inicio > Configuración avanzada > Reglas de entrada > borra **Phone Steering Wheel**.

## Para los curiosos

- `serveur/volant.py`: el servidor del PC (Python, websockets, vgamepad). Sirve la página del volante por HTTPS en el puerto 8443, y una página de instalación por HTTP en el puerto 8080.
- `page/`: la página del teléfono (HTML, CSS, JavaScript, sin bibliotecas). Habla 10 idiomas y usa el del teléfono (inglés si el idioma del teléfono no está entre ellos).
- `profils/*.json`: los botones de cada juego. **Para añadir un juego**, copia `beamng.json`, cambia el nombre y los botones, y reinicia el volante.
- `serveur/qr.py`: un pequeño generador de códigos QR sin dependencias.

Las ideas y los errores se pueden contar en la pestaña **Issues**. Si te gusta el proyecto, una estrella ayuda.

## Licencia

**Gratis para uso personal y otros usos no comerciales**, bajo la [PolyForm Noncommercial License 1.0.0](LICENSE). Puedes usarlo, cambiarlo y compartirlo, siempre que no sea para ganar dinero.

**El uso comercial necesita una licencia de pago.** Eso incluye venderlo, ponerlo en un producto de pago o usarlo en una empresa. Abre una issue con el título **Commercial license** y te responderemos.

Es "source-available" (código disponible), no código abierto según la OSI. Los iconos y las bibliotecas mantienen sus propias licencias: mira [CREDITS.md](CREDITS.md).

Solo el texto en inglés del archivo LICENSE es jurídicamente vinculante. Esta traducción es solo una ayuda.
