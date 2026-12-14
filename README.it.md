<p align="center"><img src="docs/images/hero_en.png" alt="Phone Steering Wheel: inclina il tuo iPhone per sterzare" width="100%"></p>

<p align="center"><a href="README.md">English</a> · <a href="README.fr.md">Français</a> · <a href="README.es.md">Español</a> · <b>Italiano</b> · <a href="README.pt.md">Português</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a></p>

# Phone Steering Wheel

Tieni il tuo iPhone come un volante e inclinalo per sterzare. Acceleratore, freno e pulsanti sono sullo schermo.
Il tuo PC pensa che sia collegato un **controller Xbox 360**. Per questo funziona in **BeamNG.drive**, **Euro Truck Simulator 2** e in quasi tutti i giochi di guida che accettano un controller.

- Gratis per uso personale.
- Non devi installare nessuna app sul telefono. Tutto funziona in Safari.
- Tutto resta a casa tua, sul tuo Wi-Fi. Niente va su Internet.

<p align="center"><img src="docs/images/tilt_en.gif" alt="Inclinando il telefono, il volante gira" width="70%"></p>

## Che cosa ti serve

- Un **PC con Windows 10 o 11**: quello su cui giochi.
- Un **iPhone**. Android dovrebbe funzionare, ma non l'abbiamo ancora provato.
- Il telefono e il PC sullo **stesso Wi-Fi**.
- **10 minuti**, una volta sola, per l'installazione.

## Come funziona

<p align="center"><img src="docs/images/how_it_works_en.png" alt="iPhone, Wi-Fi, PC, controller Xbox 360 virtuale, gioco" width="100%"></p>

## 1. Installa sul PC (una volta sola)

1. **Scarica.** In alto in questa pagina, clicca il pulsante verde **`<> Code`**, poi **Download ZIP**.
2. **Decomprimi.** Apri la cartella Download. Clicca con il tasto destro su **phone-steering-wheel-main.zip**, poi su **Estrai tutto...** e su **Estrai**. Si apre una cartella.
3. **Installa.** In quella cartella, fai doppio clic su **`1_INSTALL.bat`**.
   - Se Windows mostra una schermata blu con scritto "Windows ha protetto il PC": clicca **Ulteriori informazioni**, poi **Esegui comunque**. È normale per un file scaricato.
   - Si apre una finestra nera che fa quasi tutto da sola. Installa Python se non ce l'hai, poi i pezzi del volante. Aspetta, può volerci qualche minuto.
   - Si apre una finestra **ViGEmBus Setup**: è il controller virtuale. Clicca **Next**, spunta **I accept**, poi **Install**, poi **Finish**.
   - Windows chiede "Vuoi consentire a questa app di apportare modifiche al dispositivo?" (a volte due volte): clicca **Sì** ogni volta. Una volta è per il controller virtuale, l'altra per il firewall, così il tuo telefono può raggiungere il PC.
   - Alla fine la finestra dice **IT IS INSTALLED!** (È INSTALLATO!) e chiede se vuoi avviare il volante adesso. Premi **Y** (Y = sì) sulla tastiera per avviarlo subito, oppure **N** (N = no) per farlo dopo.
4. Ora sul desktop c'è un collegamento **Phone Steering Wheel**. Lo userai ogni volta che giochi.

## 2. Prepara l'iPhone (una volta sola)

Avvia il volante: fai doppio clic su **Phone Steering Wheel** sul desktop. Si apre una finestra nera: lasciala aperta. Poi il browser mostra una pagina con due codici QR.

<p align="center"><img src="docs/images/pc_page_en.png" alt="La pagina del PC con due codici QR" width="80%"></p>

Apri la **fotocamera** dell'iPhone e inquadra il codice **1. First time only** (solo la prima volta). Tocca il link giallo che appare, poi segui questi tre passi:

<p align="center"><img src="docs/images/certificate_en.png" alt="I tre passi del certificato sull'iPhone" width="100%"></p>

1. Tocca **Consenti** quando Safari chiede di scaricare un profilo.
2. Apri **Impostazioni**. In cima, tocca **Profilo scaricato**, poi **Installa** ogni volta che te lo chiedono. L'iPhone potrebbe chiederti il codice.
3. Vai in **Impostazioni > Generali > Info > Impostazioni di attendibilità dei certificati** (in fondo). Attiva **Phone Steering Wheel - local CA**, poi tocca **Continua**.

Perché? L'iPhone dà il sensore di inclinazione solo alle pagine sicure. Questo certificato viene creato sul **tuo** PC, per il **tuo** volante. Non serve a nient'altro.

**Consiglio (dopo la tua prima guida):** con il volante aperto in Safari, tocca **Condividi**, poi **Aggiungi alla schermata Home**. Avrai un'icona **Volante** che si apre a schermo intero, come una vera app.

## 3. Gioca (ogni volta)

1. Sul PC: fai doppio clic su **Phone Steering Wheel** sul desktop. **Tieni aperta la finestra nera** mentre giochi.
2. Sull'iPhone: la prima volta, inquadra il codice **2. Play** (gioca). Dopo puoi usare l'icona **Volante**.
3. Blocca la rotazione dello schermo: scorri verso il basso dall'angolo in alto a destra dell'iPhone (o verso l'alto dal basso se il tuo iPhone ha il tasto Home rotondo), poi tocca il **lucchetto con una freccia** in modo che diventi rosso.
4. Tieni il telefono **di lato**, come un vero volante, e tocca **Avvia**. Se l'iPhone chiede l'accesso al movimento, tocca **Consenti**.
5. Tieni il telefono dritto davanti a te. **Appoggia 2 dita sul volante disegnato** per centrarlo.
6. Avvia il tuo gioco. La primissima volta, prima configuralo (vedi "Configura il gioco" qui sotto).

### I comandi

<p align="center"><img src="docs/images/controls_en.png" alt="I comandi sullo schermo" width="100%"></p>

Puoi premere acceleratore e freno nello stesso momento.

Ogni gioco ha i suoi pulsanti. Cambia gioco con il pulsante delle impostazioni (in alto a destra). Qui sopra c'è la schermata di BeamNG.drive; questa è la schermata di Euro Truck Simulator 2:

<p align="center"><img src="docs/images/ets2_en.png" alt="La schermata di Euro Truck Simulator 2" width="80%"></p>

## Configura il gioco (una volta per gioco)

> Questa parte è un po' più tecnica. Chiedi aiuto a qualcuno se ti blocchi.

Il gioco vede un controller Xbox 360:

- **Sterzo**: stick sinistro, asse orizzontale.
- **Acceleratore**: grilletto destro (RT). **Freno**: grilletto sinistro (LT).
- **Pulsanti**: ogni pulsante sullo schermo è un pulsante del controller. Nel menu dei comandi del gioco, clicca un'azione, poi premi il pulsante sul telefono.

**BeamNG.drive**: Options > Controls. Il controller viene riconosciuto da solo. In *Filters*, scegli il filtro diretto per il controller, senza smussamento del gamepad, altrimenti BeamNG rallenta lo sterzo. Zona morta: 0.

**Euro Truck Simulator 2**: Options > Controls. Assegna sterzo, acceleratore e freno al controller. Metti la **non linearità tra 0 e 10 %** e la zona morta a 0. Poi assegna i pulsanti: marce, freno di stazionamento, frecce, quattro frecce, luci, clacson, motore, retarder, tergicristalli.

## Impostazioni (pulsante in alto a destra)

| Impostazione | Che cosa cambia |
|---|---|
| Gioco | BeamNG o ETS2: cambia i pulsanti e i valori iniziali |
| Angolo di sterzata massima | Più piccolo = lo sterzo reagisce più in fretta |
| Zona morta al centro | Una piccola zona al centro in cui non si muove niente |
| Curva | 1 = lineare. Più alto = più morbido al centro, più preciso in autostrada |
| Smussamento | Più alto = più morbido, ma un po' più lento |
| Inverti sterzo | Se gira dalla parte sbagliata |
| Capovolgi schermo | Se l'immagine è sottosopra |
| Ricentra | Come mettere 2 dita sul volante |
| Valori del gioco | Rimette i valori iniziali del gioco scelto |

## Se non funziona

| Che cosa vedi | Che cosa fare |
|---|---|
| Punto rosso, "Disconnesso" | Controlla che la finestra nera sia aperta sul PC e che il telefono sia sullo **stesso Wi-Fi** |
| Sempre rosso | Il firewall lo blocca. Esegui di nuovo **`1_INSTALL.bat`** e clicca **Sì** quando Windows lo chiede |
| Safari dice "Questa connessione non è privata" | Il certificato non è installato o non è attivo: rifai "Prepara l'iPhone" |
| "Nessun dato dal sensore" | Chiudi Safari del tutto (scorrilo verso l'alto), riaprilo e tocca **Consenti** |
| "Tieni il telefono un po' più dritto" | Il telefono è troppo piatto: inclinalo un po' verso di te |
| L'auto tira da una parte | Appoggia 2 dita sul volante disegnato per ricentrarlo |
| Va a scatti | Avvicinati al router, oppure metti il PC sul Wi-Fi a 5 GHz |
| La finestra nera si ferma con un errore ("10048", "address already in use") | Il volante è già aperto in un'altra finestra nera: chiudile tutte, poi riavvia |
| "Virtual Xbox 360 controller: MISSING" (controller Xbox 360 virtuale: MANCANTE) nella finestra nera, o "Manca il driver ViGEmBus" sul telefono | Esegui di nuovo **`1_INSTALL.bat`** e assicurati di cliccare **Install** in ViGEmBus Setup |
| Hai spostato la cartella del volante | Esegui di nuovo **`1_INSTALL.bat`** dal nuovo posto |
| L'icona Volante non funziona più | L'indirizzo del PC è cambiato (il router si è riavviato). Inquadra di nuovo il codice **2. Play** e rifai l'icona |

**Sicurezza:** se il telefono si disconnette per più di un terzo di secondo, il PC lascia i pedali e rimette lo sterzo al centro.

**Rete:** qualsiasi dispositivo sul tuo Wi-Fi può aprire la pagina del volante finché la finestra nera è aperta. Usalo a casa, non su un Wi-Fi pubblico, e chiudi la finestra nera quando hai finito.

## Disinstalla

1. Cancella la cartella del volante e il collegamento sul desktop.
2. Windows > Impostazioni > App: disinstalla **ViGEmBus**.
3. iPhone > Impostazioni > Generali > Gestione VPN e dispositivo: rimuovi il profilo **Phone Steering Wheel**.
4. Firewall (facoltativo): scrivi `firewall` nel menu Start > Impostazioni avanzate > Regole connessioni in entrata > cancella **Phone Steering Wheel**.

## Per i curiosi

- `serveur/volant.py`: il server del PC (Python, websockets, vgamepad). Offre la pagina del volante in HTTPS sulla porta 8443, e una pagina di installazione in HTTP sulla porta 8080.
- `page/`: la pagina del telefono (HTML, CSS, JavaScript, senza librerie). Parla 10 lingue e usa quella del telefono (inglese se la lingua del telefono non è tra queste).
- `profils/*.json`: i pulsanti di ogni gioco. **Per aggiungere un gioco**, copia `beamng.json`, cambia il nome e i pulsanti, poi riavvia il volante.
- `serveur/qr.py`: un piccolo generatore di codici QR senza dipendenze.

Idee e segnalazioni di errori sono benvenute nella scheda **Issues**. Se il progetto ti piace, una stella aiuta.

## Licenza

**Gratis per uso personale e altri usi non commerciali**, con la [PolyForm Noncommercial License 1.0.0](LICENSE). Puoi usarlo, modificarlo e condividerlo, purché non sia per guadagnare soldi.

**L'uso commerciale richiede una licenza a pagamento.** Questo include venderlo, metterlo in un prodotto a pagamento o usarlo in un'azienda. Apri una issue con il titolo **Commercial license** e ti risponderemo.

È "source-available" (codice disponibile), non open source secondo l'OSI. Le icone e le librerie mantengono le loro licenze: vedi [CREDITS.md](CREDITS.md).

Solo il testo inglese del file LICENSE ha valore legale. Questa traduzione è solo un aiuto.
