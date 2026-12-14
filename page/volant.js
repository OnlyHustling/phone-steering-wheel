// Phone steering wheel: the page that runs on the phone.
// Sensors -> steering; fingers -> pedals and buttons; sent to the PC over WebSocket.
"use strict";

// Version shown in the top bar: proves the phone has the latest version.
const VERSION = "3.3";

// Button order: must stay identical to PAD in serveur/volant.py.
const PAD = ["A", "B", "X", "Y", "LB", "RB", "BACK", "START", "LS", "RS", "HAUT", "BAS", "GAUCHE", "DROITE"];
const DEFAUT = { angleMax: 70, zoneMorte: 0.01, courbe: 1.2, lissage: 0.15 };
const $ = (id) => document.getElementById(id);
const app = $("app");
// iOS reports gravity one way, Android the opposite (used to pick the screen side).
const IOS = /iPhone|iPad|iPod/.test(navigator.userAgent)
  || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);

// ------------------------------------------------------------------ language
// English by default; the phone's language if supported (en, fr, es, it, pt, de, ar, hi, zh, ja).
// A missing key falls back to English. Arabic is only shown as text: the page stays dir="ltr"
// (brake on the left, throttle on the right must never be mirrored).
const TEXTES = {
  en: {
    app_name: "Phone Steering Wheel",
    disconnected: "Disconnected",
    connected: "Connected",
    connecting: "Connecting...",
    taken_over: "Taken by another screen. Tap here",
    paused: "Paused",
    brake: "BRAKE",
    throttle: "THROTTLE",
    settings: "Settings",
    recenter_hint: "2 fingers here = recenter",
    game: "Game",
    angle: "Steering angle for full lock:",
    deadzone: "Center deadzone:",
    curve: "Curve (1 = linear, higher = softer in the center):",
    smoothing: "Smoothing:",
    invert: "Invert steering",
    recenter: "Recenter",
    flip: "Flip screen",
    defaults: "Game defaults",
    close: "Close",
    start_1: "Hold the iPhone in landscape, like a steering wheel.",
    start_2: "iPhone rotation lock: on.",
    start: "Start",
    warn_recenter_landscape: "Hold the phone in landscape to recenter",
    warn_too_tilted: "Tilted too far to recenter: hold it level",
    warn_no_gamepad: "The PC has no virtual gamepad (ViGEmBus driver missing)",
    warn_flat: "Hold the phone a bit more upright",
    warn_portrait: "Turn the phone to landscape, like a steering wheel",
    warn_no_sensors: "No sensor data",
    sensors_line: "Sensors: {sensors} · gyroscope: {gyro} · gyro axis: {axis} · round trip: {rtt}",
    sensors_ok: "OK",
    sensors_none: "no data",
    yes: "yes",
    no: "no",
    learning: "learning",
    err_denied: "Sensors denied. Fully close Safari and try again.",
    err_unavailable: "Sensors unavailable: the page must be served over https. {err}",
    warn_insecure: "Warning: insecure page, sensors will be blocked."
  },
  fr: {
    app_name: "Volant",
    disconnected: "déconnecté",
    connected: "connecté",
    connecting: "connexion…",
    taken_over: "pris par un autre écran · touche ici",
    paused: "en pause",
    brake: "FREIN",
    throttle: "GAZ",
    settings: "Réglages",
    recenter_hint: "2 doigts ici = recentrer",
    game: "Jeu",
    angle: "Inclinaison pour braquer à fond :",
    deadzone: "Zone morte au centre :",
    curve: "Courbe (1 = linéaire, plus = plus doux au centre) :",
    smoothing: "Lissage :",
    invert: "Inverser la direction",
    recenter: "Recentrer",
    flip: "Retourner l'écran",
    defaults: "Valeurs du jeu",
    close: "Fermer",
    start_1: "Tiens l'iPhone en paysage, comme un volant.",
    start_2: "Verrou de rotation de l'iPhone : activé.",
    start: "Démarrer",
    warn_recenter_landscape: "Tiens le téléphone en paysage pour recentrer",
    warn_too_tilted: "Trop penché pour recentrer : remets-le droit",
    warn_no_gamepad: "Le PC n'a pas de manette virtuelle (pilote ViGEmBus manquant)",
    warn_flat: "Redresse un peu le téléphone",
    warn_portrait: "Tourne le téléphone en paysage, comme un volant",
    warn_no_sensors: "Aucune mesure des capteurs",
    sensors_line: "Capteurs : {sensors} · gyroscope : {gyro} · axe gyro : {axis} · aller-retour : {rtt}",
    sensors_ok: "OK",
    sensors_none: "aucune mesure",
    yes: "oui",
    no: "non",
    learning: "en apprentissage",
    err_denied: "Capteurs refusés. Ferme Safari complètement et réessaie.",
    err_unavailable: "Capteurs indisponibles : la page doit être en https. {err}",
    warn_insecure: "Attention : page non sécurisée, les capteurs seront bloqués."
  },
  es: {
    app_name: "Volante del móvil",
    disconnected: "Desconectado",
    connected: "Conectado",
    connecting: "Conectando...",
    taken_over: "Otra pantalla tiene el control. Toca aquí",
    paused: "En pausa",
    brake: "FRENO",
    throttle: "GAS",
    settings: "Ajustes",
    recenter_hint: "2 dedos aquí = recentrar",
    game: "Juego",
    angle: "Ángulo de giro para el volante a tope:",
    deadzone: "Zona muerta central:",
    curve: "Curva (1 = lineal, más alto = más suave en el centro):",
    smoothing: "Suavizado:",
    invert: "Invertir dirección",
    recenter: "Recentrar",
    flip: "Voltear pantalla",
    defaults: "Valores del juego",
    close: "Cerrar",
    start_1: "Sujeta el iPhone en horizontal, como un volante.",
    start_2: "Bloqueo de rotación del iPhone: activado.",
    start: "Iniciar",
    warn_recenter_landscape: "Sujeta el móvil en horizontal para recentrar",
    warn_too_tilted: "Demasiado inclinado para recentrar: ponlo recto",
    warn_no_gamepad: "El PC no tiene mando virtual (falta el controlador ViGEmBus)",
    warn_flat: "Pon el móvil un poco más vertical",
    warn_portrait: "Gira el móvil a horizontal, como un volante",
    warn_no_sensors: "Sin datos de los sensores",
    sensors_line: "Sensores: {sensors} · giroscopio: {gyro} · eje del giroscopio: {axis} · ida y vuelta: {rtt}",
    sensors_ok: "OK",
    sensors_none: "sin datos",
    yes: "sí",
    no: "no",
    learning: "aprendiendo",
    err_denied: "Sensores denegados. Cierra Safari por completo y vuelve a intentarlo.",
    err_unavailable: "Sensores no disponibles: la página debe servirse por https. {err}",
    warn_insecure: "Atención: página no segura, los sensores se bloquearán."
  },
  it: {
    app_name: "Volante del telefono",
    disconnected: "Disconnesso",
    connected: "Connesso",
    connecting: "Connessione...",
    taken_over: "Controllato da un altro schermo. Tocca qui",
    paused: "In pausa",
    brake: "FRENO",
    throttle: "GAS",
    settings: "Impostazioni",
    recenter_hint: "2 dita qui = ricentra",
    game: "Gioco",
    angle: "Angolo di sterzata per il fondocorsa:",
    deadzone: "Zona morta al centro:",
    curve: "Curva (1 = lineare, più alto = più morbido al centro):",
    smoothing: "Livellamento:",
    invert: "Inverti sterzo",
    recenter: "Ricentra",
    flip: "Capovolgi schermo",
    defaults: "Valori del gioco",
    close: "Chiudi",
    start_1: "Tieni l'iPhone in orizzontale, come un volante.",
    start_2: "Blocco rotazione dell'iPhone: attivo.",
    start: "Avvia",
    warn_recenter_landscape: "Tieni il telefono in orizzontale per ricentrare",
    warn_too_tilted: "Troppo inclinato per ricentrare: tienilo dritto",
    warn_no_gamepad: "Il PC non ha un gamepad virtuale (manca il driver ViGEmBus)",
    warn_flat: "Tieni il telefono un po' più verticale",
    warn_portrait: "Ruota il telefono in orizzontale, come un volante",
    warn_no_sensors: "Nessun dato dai sensori",
    sensors_line: "Sensori: {sensors} · giroscopio: {gyro} · asse del giroscopio: {axis} · andata e ritorno: {rtt}",
    sensors_ok: "OK",
    sensors_none: "nessun dato",
    yes: "sì",
    no: "no",
    learning: "in apprendimento",
    err_denied: "Sensori negati. Chiudi completamente Safari e riprova.",
    err_unavailable: "Sensori non disponibili: la pagina deve essere servita in https. {err}",
    warn_insecure: "Attenzione: pagina non sicura, i sensori verranno bloccati."
  },
  pt: {
    app_name: "Volante no celular",
    disconnected: "Desconectado",
    connected: "Conectado",
    connecting: "Conectando...",
    taken_over: "Controlado por outra tela. Toque aqui",
    paused: "Em pausa",
    brake: "FREIO",
    throttle: "ACELERA",
    settings: "Ajustes",
    recenter_hint: "2 dedos aqui = recentralizar",
    game: "Jogo",
    angle: "Ângulo de giro para esterçar até o fim:",
    deadzone: "Zona morta no centro:",
    curve: "Curva (1 = linear, maior = mais suave no centro):",
    smoothing: "Suavização:",
    invert: "Inverter direção",
    recenter: "Recentralizar",
    flip: "Virar tela",
    defaults: "Valores do jogo",
    close: "Fechar",
    start_1: "Segure o iPhone na horizontal, como um volante.",
    start_2: "Bloqueio de rotação do iPhone: ativado.",
    start: "Iniciar",
    warn_recenter_landscape: "Segure o celular na horizontal para recentralizar",
    warn_too_tilted: "Muito inclinado para recentralizar: deixe-o nivelado",
    warn_no_gamepad: "O PC não tem controle virtual (driver ViGEmBus ausente)",
    warn_flat: "Deixe o celular um pouco mais em pé",
    warn_portrait: "Gire o celular para a horizontal, como um volante",
    warn_no_sensors: "Sem dados dos sensores",
    sensors_line: "Sensores: {sensors} · giroscópio: {gyro} · eixo do giroscópio: {axis} · ida e volta: {rtt}",
    sensors_ok: "OK",
    sensors_none: "sem dados",
    yes: "sim",
    no: "não",
    learning: "aprendendo",
    err_denied: "Sensores negados. Feche o Safari por completo e tente de novo.",
    err_unavailable: "Sensores indisponíveis: a página precisa ser servida por https. {err}",
    warn_insecure: "Atenção: página insegura, os sensores serão bloqueados."
  },
  de: {
    app_name: "Handy-Lenkrad",
    disconnected: "Getrennt",
    connected: "Verbunden",
    connecting: "Verbinde...",
    taken_over: "Von anderem Bildschirm übernommen. Hier tippen",
    paused: "Pausiert",
    brake: "BREMSE",
    throttle: "GAS",
    settings: "Einstellungen",
    recenter_hint: "2 Finger hier = zentrieren",
    game: "Spiel",
    angle: "Lenkwinkel für vollen Einschlag:",
    deadzone: "Totzone in der Mitte:",
    curve: "Kurve (1 = linear, höher = sanfter in der Mitte):",
    smoothing: "Glättung:",
    invert: "Lenkung umkehren",
    recenter: "Zentrieren",
    flip: "Bildschirm drehen",
    defaults: "Spielvorgaben",
    close: "Schließen",
    start_1: "Halte das iPhone quer, wie ein Lenkrad.",
    start_2: "iPhone-Rotationssperre: an.",
    start: "Start",
    warn_recenter_landscape: "Halte das Handy quer, um zu zentrieren",
    warn_too_tilted: "Zu schräg zum Zentrieren: halte es waagerecht",
    warn_no_gamepad: "Der PC hat keinen virtuellen Controller (ViGEmBus-Treiber fehlt)",
    warn_flat: "Halte das Handy etwas aufrechter",
    warn_portrait: "Drehe das Handy ins Querformat, wie ein Lenkrad",
    warn_no_sensors: "Keine Sensordaten",
    sensors_line: "Sensoren: {sensors} · Gyroskop: {gyro} · Gyro-Achse: {axis} · Umlaufzeit: {rtt}",
    sensors_ok: "OK",
    sensors_none: "keine Daten",
    yes: "ja",
    no: "nein",
    learning: "lernt",
    err_denied: "Sensoren verweigert. Safari komplett schließen und erneut versuchen.",
    err_unavailable: "Sensoren nicht verfügbar: Die Seite muss über https ausgeliefert werden. {err}",
    warn_insecure: "Achtung: unsichere Seite, die Sensoren werden blockiert."
  },
  ar: {
    app_name: "مقود الهاتف",
    disconnected: "غير متصل",
    connected: "متصل",
    connecting: "جارٍ الاتصال...",
    taken_over: "تم التحكم من شاشة أخرى. اضغط هنا",
    paused: "متوقف مؤقتًا",
    brake: "الفرامل",
    throttle: "الوقود",
    settings: "الإعدادات",
    recenter_hint: "إصبعان هنا = إعادة التوسيط",
    game: "اللعبة",
    angle: "زاوية الميل للانعطاف الكامل:",
    deadzone: "المنطقة الميتة في المنتصف:",
    curve: "المنحنى (1 = خطي، الأعلى = أنعم في المنتصف):",
    smoothing: "التنعيم:",
    invert: "عكس التوجيه",
    recenter: "إعادة التوسيط",
    flip: "قلب الشاشة",
    defaults: "إعدادات اللعبة الافتراضية",
    close: "إغلاق",
    start_1: "أمسك الآيفون بالعرض، مثل المقود.",
    start_2: "قفل تدوير الآيفون: مفعّل.",
    start: "ابدأ",
    warn_recenter_landscape: "أمسك الهاتف بالعرض لإعادة التوسيط",
    warn_too_tilted: "الهاتف مائل جدًا لإعادة التوسيط: أمسكه مستويًا",
    warn_no_gamepad: "لا يملك الكمبيوتر وحدة تحكم افتراضية (برنامج ViGEmBus غير مثبّت)",
    warn_flat: "أمسك الهاتف بشكل أكثر استقامة قليلًا",
    warn_portrait: "أدر الهاتف إلى الوضع العرضي، مثل المقود",
    warn_no_sensors: "لا توجد بيانات من المستشعرات",
    sensors_line: "المستشعرات: {sensors} · الجيروسكوب: {gyro} · محور الجيروسكوب: {axis} · زمن الذهاب والإياب: {rtt}",
    sensors_ok: "يعمل",
    sensors_none: "لا بيانات",
    yes: "نعم",
    no: "لا",
    learning: "قيد التعلّم",
    err_denied: "تم رفض المستشعرات. أغلق Safari تمامًا وحاول مجددًا.",
    err_unavailable: "المستشعرات غير متاحة: يجب تقديم الصفحة عبر https. {err}",
    warn_insecure: "تنبيه: الصفحة غير آمنة وسيتم حظر المستشعرات."
  },
  hi: {
    app_name: "फ़ोन स्टीयरिंग व्हील",
    disconnected: "कनेक्ट नहीं है",
    connected: "कनेक्ट है",
    connecting: "कनेक्ट हो रहा है...",
    taken_over: "दूसरी स्क्रीन ने नियंत्रण ले लिया। यहाँ टैप करें",
    paused: "रुका हुआ",
    brake: "ब्रेक",
    throttle: "गैस",
    settings: "सेटिंग",
    recenter_hint: "यहाँ 2 उँगलियाँ = केंद्र पर लाएँ",
    game: "गेम",
    angle: "पूरा मोड़ने के लिए झुकाव का कोण:",
    deadzone: "बीच का डेडज़ोन:",
    curve: "कर्व (1 = सीधा, ज़्यादा = बीच में नरम):",
    smoothing: "स्मूदिंग:",
    invert: "स्टीयरिंग उलटें",
    recenter: "केंद्र पर लाएँ",
    flip: "स्क्रीन पलटें",
    defaults: "गेम के डिफ़ॉल्ट",
    close: "बंद करें",
    start_1: "iPhone को आड़ा (लैंडस्केप) पकड़ें, स्टीयरिंग व्हील की तरह।",
    start_2: "iPhone का रोटेशन लॉक: चालू।",
    start: "शुरू करें",
    warn_recenter_landscape: "केंद्र पर लाने के लिए फ़ोन को आड़ा पकड़ें",
    warn_too_tilted: "केंद्र पर लाने के लिए बहुत झुका है: इसे सीधा रखें",
    warn_no_gamepad: "PC में वर्चुअल गेमपैड नहीं है (ViGEmBus ड्राइवर नहीं मिला)",
    warn_flat: "फ़ोन को थोड़ा और खड़ा पकड़ें",
    warn_portrait: "फ़ोन को आड़ा घुमाएँ, स्टीयरिंग व्हील की तरह",
    warn_no_sensors: "सेंसर का कोई डेटा नहीं",
    sensors_line: "सेंसर: {sensors} · जायरोस्कोप: {gyro} · जायरो अक्ष: {axis} · राउंड ट्रिप: {rtt}",
    sensors_ok: "OK",
    sensors_none: "कोई डेटा नहीं",
    yes: "हाँ",
    no: "नहीं",
    learning: "सीख रहा है",
    err_denied: "सेंसर की अनुमति नहीं मिली। Safari को पूरी तरह बंद करके फिर कोशिश करें।",
    err_unavailable: "सेंसर उपलब्ध नहीं हैं: पेज https पर होना चाहिए। {err}",
    warn_insecure: "सावधान: पेज सुरक्षित नहीं है, सेंसर ब्लॉक हो जाएँगे।"
  },
  zh: {
    app_name: "手机方向盘",
    disconnected: "已断开",
    connected: "已连接",
    connecting: "正在连接...",
    taken_over: "已被另一块屏幕接管。点按此处",
    paused: "已暂停",
    brake: "刹车",
    throttle: "油门",
    settings: "设置",
    recenter_hint: "两指按此处 = 回正",
    game: "游戏",
    angle: "打满方向所需的倾斜角度：",
    deadzone: "中间死区：",
    curve: "曲线（1 = 线性，越大中间越柔和）：",
    smoothing: "平滑：",
    invert: "反转转向",
    recenter: "回正",
    flip: "翻转屏幕",
    defaults: "游戏默认值",
    close: "关闭",
    start_1: "请横向握持 iPhone，就像握方向盘。",
    start_2: "iPhone 旋转锁定：已开启。",
    start: "开始",
    warn_recenter_landscape: "请横向握持手机以回正",
    warn_too_tilted: "倾斜过大，无法回正：请放平",
    warn_no_gamepad: "电脑没有虚拟手柄（缺少 ViGEmBus 驱动）",
    warn_flat: "请把手机再竖起一点",
    warn_portrait: "请把手机转为横向，就像方向盘",
    warn_no_sensors: "没有传感器数据",
    sensors_line: "传感器：{sensors} · 陀螺仪：{gyro} · 陀螺仪轴：{axis} · 往返延迟：{rtt}",
    sensors_ok: "正常",
    sensors_none: "无数据",
    yes: "是",
    no: "否",
    learning: "学习中",
    err_denied: "传感器被拒绝。请完全关闭 Safari 后重试。",
    err_unavailable: "传感器不可用：页面必须通过 https 提供。{err}",
    warn_insecure: "注意：页面不安全，传感器将被阻止。"
  },
  ja: {
    app_name: "スマホハンドル",
    disconnected: "未接続",
    connected: "接続済み",
    connecting: "接続中...",
    taken_over: "別の画面が操作中です。ここをタップ",
    paused: "一時停止中",
    brake: "ブレーキ",
    throttle: "アクセル",
    settings: "設定",
    recenter_hint: "ここを2本指 = センター合わせ",
    game: "ゲーム",
    angle: "フルロックまでの傾き角度:",
    deadzone: "中央の不感帯:",
    curve: "カーブ (1 = リニア、大きいほど中央がやわらかい):",
    smoothing: "スムージング:",
    invert: "ステアリングを反転",
    recenter: "センター合わせ",
    flip: "画面を反転",
    defaults: "ゲームの初期値",
    close: "閉じる",
    start_1: "iPhoneをハンドルのように横向きに持ってください。",
    start_2: "iPhoneの画面回転ロック: オン。",
    start: "スタート",
    warn_recenter_landscape: "センター合わせはスマホを横向きに持ってください",
    warn_too_tilted: "傾きすぎてセンター合わせできません。水平に持ってください",
    warn_no_gamepad: "PCに仮想ゲームパッドがありません (ViGEmBusドライバーがありません)",
    warn_flat: "スマホをもう少し立てて持ってください",
    warn_portrait: "ハンドルのようにスマホを横向きにしてください",
    warn_no_sensors: "センサーのデータがありません",
    sensors_line: "センサー: {sensors} · ジャイロ: {gyro} · ジャイロ軸: {axis} · 往復時間: {rtt}",
    sensors_ok: "OK",
    sensors_none: "データなし",
    yes: "はい",
    no: "いいえ",
    learning: "学習中",
    err_denied: "センサーが拒否されました。Safariを完全に終了してもう一度お試しください。",
    err_unavailable: "センサーを利用できません。ページはhttpsで提供する必要があります。{err}",
    warn_insecure: "注意: 安全でないページのため、センサーはブロックされます。"
  }
};
// First supported language of the phone's list (navigator.languages), matched on the primary
// subtag ("pt-BR" -> "pt"). Falls back to navigator.language, then to English.
function choisirLangue(liste) {
  for (const l of liste || []) {
    const p = String(l).toLowerCase().split(/[-_]/)[0];
    if (Object.prototype.hasOwnProperty.call(TEXTES, p)) return p;
  }
  return "en";
}
const LANG = choisirLangue(navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || "en"]);
function t(cle, vars) {
  let s = (TEXTES[LANG] && TEXTES[LANG][cle]) ?? TEXTES.en[cle] ?? cle;
  if (vars) s = s.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? vars[k] : m));
  return s;
}
document.documentElement.lang = LANG;
if (LANG === "ar" || LANG === "hi") {
  // letter-spacing breaks the joined letters of Arabic and the headline bar of Devanagari
  const st = document.createElement("style");
  st.textContent = ".pedale span, .touche small, #aide { letter-spacing: 0 !important; }";
  document.head.appendChild(st);
}
document.title = t("app_name");
{
  const m = document.querySelector('meta[name="apple-mobile-web-app-title"]');
  if (m) m.setAttribute("content", LANG === "fr" ? "Volant" : "Wheel");
  document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll("[data-i18n-aria]").forEach((el) => { el.setAttribute("aria-label", t(el.dataset.i18nAria)); });
}

// ------------------------------------------------------------------ state
const etat = { d: 0, g: 0, f: 0, k: 0 };
let profils = {}, profilCle = localStorage.getItem("volant.profil") || "beamng", R = { ...DEFAUT };
let inverser = localStorage.getItem("volant.inverser") === "1";
let retourne = localStorage.getItem("volant.retourne") === "1";

// ------------------------------------------------------------------ haptics
// iOS 18+: toggling an <input switch> triggers haptic feedback.
// Android: navigator.vibrate. Only works inside a user gesture.
function haptique() {
  if (navigator.vibrate) { navigator.vibrate(12); return; }
  try {
    const l = document.createElement("label"); l.ariaHidden = "true"; l.style.display = "none";
    const i = document.createElement("input"); i.type = "checkbox"; i.setAttribute("switch", "");
    l.appendChild(i); document.head.appendChild(l); l.click(); document.head.removeChild(l);
  } catch (e) { /* nothing */ }
}

// ------------------------------------------------------------------ layout
// The iPhone stays in portrait (rotation lock): we draw the page rotated by 90 degrees.
let rot = 0;           // 0, 90 or -90
let hautADroite = null; // true if the right edge of the phone (in portrait) is on top
function miseEnPage() {
  const W = innerWidth, H = innerHeight;
  if (H > W) {
    let r = hautADroite === false ? -90 : 90;  // 90: the top of the page goes to the right edge
    if (retourne) r = -r;
    rot = r;
    app.style.width = H + "px"; app.style.height = W + "px";
    app.style.transform = r === 90 ? `rotate(90deg) translate(0, -${W}px)` : `rotate(-90deg) translate(-${H}px, 0)`;
  } else {
    rot = 0; app.style.width = "100vw"; app.style.height = "100vh"; app.style.transform = "none";
  }
}
// Screen -> page coordinates (ax, ay).
function versApp(x, y) {
  const W = innerWidth, H = innerHeight;
  if (rot === 90) return [y, W - x];
  if (rot === -90) return [H - y, x];
  return [x, y];
}
addEventListener("resize", miseEnPage);

// ------------------------------------------------------------------ sensors and fusion
// Steering = rotation of the phone around the axis perpendicular to the screen.
// Gravity: absolute reference, no drift, but noisy. Gyroscope: fast, but drifts.
// Complementary filter: the gyroscope gives the speed, gravity slowly corrects it.
// Neutral is the landscape axis (gravity along the long edge), not the phone position
// when "Start" is pressed: otherwise, pressing in portrait then turning to landscape
// gave a 90 degree offset, so permanent full lock. "Recenter" adds a small
// offset (at most +/-35 degrees) on top of that axis.
let base = null, decalage = 0, theta = 0, dernierT = 0, absolu = 0, prevAcc = null;
let sortieLissee = 0, nbMesures = 0, aGyro = false, aPlat = false;
let enPortrait = false, debutTropTourne = 0;
const DECALAGE_MAX = 35;

// Which gyroscope axis really follows the wheel rotation? The standard says "alpha", but
// Safari on iPhone does not always order the axes like the standard. We do not guess: we
// compare each axis with the motion measured from gravity, and keep the one that follows it.
// Until an axis is certain, steering comes from gravity alone (no lag, a bit noisier).
// The choice is kept from one visit to the next.
const AXES = ["alpha", "beta", "gamma"];
try { if (localStorage.getItem("volant.axeVer") !== "31") { localStorage.removeItem("volant.axe"); localStorage.removeItem("volant.signe"); localStorage.setItem("volant.axeVer", "31"); } } catch (e) {}
// Measured on iPhone (median gain -1.1 over 432 windows): gamma, sign -1.
let axeGyro = AXES.includes(localStorage.getItem("volant.axe")) ? localStorage.getItem("volant.axe") : (IOS ? "gamma" : null);
if (IOS) axeGyro = "gamma";
let signeGyro = localStorage.getItem("volant.signe") ? (Number(localStorage.getItem("volant.signe")) === -1 ? -1 : 1) : (IOS ? -1 : 1);
if (IOS) signeGyro = -1;
const choix = { n: 0, dd: 0, s: [0, 0, 0], xx: [0, 0, 0] };            // sliding memory (~4 s of motion)
const fen = { n: 0, dd: 0, s: [0, 0, 0], xx: [0, 0, 0], ecart: 0, ne: 0 }; // diagnostic window
const correl = (o, i) => (o.dd > 0 && o.xx[i] > 0 ? o.s[i] / Math.sqrt(o.dd * o.xx[i]) : 0);

// We compare slices of about 0.1 s, without overlap: sample by sample, the noise of the
// differentiated gravity hides everything. dAcc = how much the angle (gravity) turned over the
// slice; v = how much each gyroscope axis turned over the same slice.
const histo = [];   // [acc, cumulAlpha, cumulBeta, cumulGamma]; cleared on every gap or jump
const cumul = [0, 0, 0];
let tenue = 0, sensVus = 0;   // tenue: number of evaluations in a row with the same choice; sensVus: left/right direction bits
function memoriser(cle, val) { try { if (val === null) localStorage.removeItem(cle); else localStorage.setItem(cle, val); } catch (e) { /* private mode */ } }

function suivreGyro(acc, rr, dt) {
  for (let i = 0; i < 3; i++) { const x = Number(rr[AXES[i]]); cumul[i] += (Number.isFinite(x) ? x : 0) * dt; }
  histo.push([acc, cumul[0], cumul[1], cumul[2]]);
  if (histo.length < 7) return 0;
  const vieux = histo[0];
  histo.length = 0; histo.push([acc, cumul[0], cumul[1], cumul[2]]);   // the next slice starts here
  const dAcc = enroule(acc - vieux[0]);
  if (!Number.isFinite(dAcc) || Math.abs(dAcc) < 3) return dAcc;     // not enough motion to judge
  apprendreAxe(dAcc, [cumul[0] - vieux[1], cumul[1] - vieux[2], cumul[2] - vieux[3]]);
  return dAcc;
}

function apprendreAxe(dAcc, v) {
  if (!v.every(Number.isFinite)) return;
  const decroit = 0.97;   // per 0.1 s slice: forgets within a few seconds of motion
  choix.dd = choix.dd * decroit + dAcc * dAcc; choix.n = choix.n * decroit + 1;
  fen.dd += dAcc * dAcc; fen.n++;
  for (let i = 0; i < 3; i++) {
    choix.s[i] = choix.s[i] * decroit + dAcc * v[i]; choix.xx[i] = choix.xx[i] * decroit + v[i] * v[i];
    fen.s[i] += dAcc * v[i]; fen.xx[i] += v[i] * v[i];
  }
  sensVus |= dAcc > 0 ? 1 : 2;
  if (IOS) return;   // iPhone: axis locked to gamma -1 (measured on 14/12), we only measure for diagnostics
  if (choix.n < 8 || sensVus !== 3) return;   // at least 8 slices, in both directions
  // The right axis follows the motion (strong correlation) AND at the same speed (gain close to 1):
  // another axis can move at the same time when tilting a bit, but much more slowly.
  const c = [0, 1, 2].map((i) => correl(choix, i));
  const gain = [0, 1, 2].map((i) => (choix.xx[i] > 0 ? Math.abs(choix.s[i] / choix.xx[i]) : 0));
  const actuel = axeGyro ? AXES.indexOf(axeGyro) : -1;
  // The current axis no longer holds: forget it (back to gravity alone, no lag).
  if (actuel >= 0 && (Math.abs(c[actuel]) < 0.25 || gain[actuel] < 0.6 || gain[actuel] > 1.6)) {
    axeGyro = null; tenue = 0; memoriser("volant.axe", null); memoriser("volant.signe", null);
  }
  const candidats = [0, 1, 2].filter((i) => Math.abs(c[i]) > 0.6 && gain[i] > 0.8 && gain[i] < 1.25);
  let best = candidats.sort((a, b) => Math.abs(c[b]) - Math.abs(c[a]))[0];
  const enPlace = axeGyro ? AXES.indexOf(axeGyro) : -1;
  if (best !== undefined && enPlace >= 0 && best !== enPlace && Math.abs(c[best]) < Math.abs(c[enPlace]) + 0.1) best = enPlace;
  if (best === undefined) { tenue = 0; return; }
  const axe = AXES[best], signe = c[best] > 0 ? 1 : -1;
  if (axe !== axeGyro || signe !== signeGyro) { axeGyro = axe; signeGyro = signe; tenue = 0; }
  tenue++;
  if (tenue === 3) { memoriser("volant.axe", axe); memoriser("volant.signe", String(signe)); }   // kept only if it holds
}

const enroule = (a) => ((a + 540) % 360) - 180;

function surMouvement(e) {
  const g = e.accelerationIncludingGravity;
  if (!g) return;
  // iOS gives the gravity vector; Android gives its opposite: we convert everything to "pointing down".
  let gx = Number(g.x), gy = Number(g.y);
  if (g.x === null || g.y === null || !Number.isFinite(gx) || !Number.isFinite(gy)) return;
  if (!IOS) { gx = -gx; gy = -gy; }
  dernierG = [gx, gy];
  const norme = Math.hypot(gx, gy);
  const t = performance.now();
  const dt = dernierT ? (t - dernierT) / 1000 : 0;
  dernierT = t; nbMesures++;

  // Screen side: decided only when the phone is clearly in landscape,
  // so it never flips in the middle of a turn (no flip below about +/-130 degrees).
  if (Math.abs(gx) > 6) {
    const h = gx < 0;  // gravity toward -x: the +x (right) side is up
    if (h !== hautADroite) {
      hautADroite = h; miseEnPage();
      base = h ? 180 : 0;          // gravity angle when the phone is held level in landscape
      theta = 0; prevAcc = null; sortieLissee = 0; histo.length = 0;
    }
  }
  aPlat = norme < 3;  // phone almost flat: gravity no longer says anything about steering
  absolu = Math.atan2(gy, gx) * 180 / Math.PI;
  // Never seen in landscape: no steering (wait until the phone is turned).
  // Back to portrait after landscape: more than 80 degrees for 0.8 s (a real turn is
  // already at the stop at angleMax and does not stay that long at 90 degrees); we leave it below 60.
  const ecartAxe = base === null ? 0 : Math.abs(enroule(absolu - base));
  if (aPlat || ecartAxe < 60) debutTropTourne = 0;
  else if (ecartAxe > 80 && !debutTropTourne) debutTropTourne = t;
  enPortrait = !aPlat && (base === null || (debutTropTourne > 0 && t - debutTropTourne > 800));
  const acc = base === null ? 0 : enroule(absolu - base - decalage);
  if (base === null || enPortrait) { theta = 0; prevAcc = null; histo.length = 0; calculerDirection(); envoyer(); return; }

  const rr = e.rotationRate;
  if (rr && rr.alpha !== null && rr.alpha !== undefined) aGyro = true;
  if (rr && aGyro && !aPlat && dt > 0 && dt < 0.1) {
    const dAcc = suivreGyro(acc, rr, dt);
    if (Math.abs(dAcc) > 5) { fen.ecart += Math.abs(acc - theta); fen.ne++; }   // error during a real steering move
  } else { histo.length = 0; }   // gap, flat, or no gyroscope: the current slice is worthless
  const w = rr && axeGyro && rr[axeGyro] !== null && rr[axeGyro] !== undefined ? Number(rr[axeGyro]) : NaN;
  if (Number.isFinite(w) && dt > 0 && dt < 0.1) {
    const predit = theta + signeGyro * w * dt;
    const k = aPlat ? 1 : Math.exp(-dt / 0.4);  // time constant 0.4 s, whatever the sample rate
    theta = predit + (1 - k) * enroule(acc - predit);
  } else {
    theta = acc;
  }
  prevAcc = acc;
  calculerDirection();
  envoyer();
}

function calculerDirection() {
  let x = theta / R.angleMax;
  if (inverser) x = -x;
  x = Math.max(-1, Math.min(1, x));
  const a = Math.abs(x), z = R.zoneMorte;
  let v = a <= z ? 0 : (a - z) / (1 - z);
  v = Math.pow(v, R.courbe) * Math.sign(x);
  sortieLissee += (1 - R.lissage) * (v - sortieLissee);
  etat.d = sortieLissee;
}

function recentrer() {
  // The offset is measured from the landscape axis and stays small: a recenter done
  // in portrait or with the phone tilted far is refused (otherwise permanent full lock).
  if (base === null || aPlat) { avertir(t("warn_recenter_landscape")); return; }
  const ecart = enroule(absolu - base);
  if (Math.abs(ecart) > DECALAGE_MAX) { avertir(t("warn_too_tilted")); return; }
  decalage = ecart; histo.length = 0;
  theta = 0; sortieLissee = 0; prevAcc = null; etat.d = 0;
  haptique();
}

let finAvis = 0;
function avertir(texte) {
  const av = $("avertissement");
  if (av.dataset.fixe) return;
  av.textContent = texte; finAvis = performance.now() + 2500;
}

// ------------------------------------------------------------------ fingers
const touches = new Map();      // identifier -> {zone, el}
const appuisBouton = new Map(); // element -> number of fingers

function valeurPedale(el, x, y) {
  const [, ay] = versApp(x, y);
  const rel = (ay - el.offsetTop) / el.offsetHeight;       // 0 at the top, 1 at the bottom
  return Math.max(0, Math.min(1, (0.92 - rel) / 0.8));     // bottom 8% = 0, top 12% = full
}

function majPedales() {
  let g = 0, f = 0;
  for (const [, t] of touches) {
    if (t.zone === "gaz") g = Math.max(g, t.v);
    if (t.zone === "frein") f = Math.max(f, t.v);
  }
  etat.g = g; etat.f = f;
}

function majMasque() {
  let k = 0;
  for (const [el, n] of appuisBouton) if (n > 0) k |= 1 << Number(el.dataset.bit);
  etat.k = k;
}

function debutToucher(ev) {
  if (ev.target.closest("#reglages")) return;
  ev.preventDefault();
  let deuxDoigtsVolant = 0;
  for (const t of ev.changedTouches) {
    const el = document.elementFromPoint(t.clientX, t.clientY);
    const zoneEl = el && el.closest("[data-zone], [data-bit]");
    if (!zoneEl) {
      if (el && el.closest("#barre") && !connecte) reprendre("toucher");  // take control back
      continue;
    }
    if (zoneEl.dataset.bit !== undefined) {
      appuisBouton.set(zoneEl, (appuisBouton.get(zoneEl) || 0) + 1);
      zoneEl.classList.add("appui");
      touches.set(t.identifier, { zone: "bouton", el: zoneEl });
      haptique();
    } else {
      const zone = zoneEl.dataset.zone;
      if (zone === "gaz" || zone === "frein") {
        touches.set(t.identifier, { zone, el: zoneEl, v: valeurPedale(zoneEl, t.clientX, t.clientY) });
      } else if (zone === "volant") {
        touches.set(t.identifier, { zone, el: zoneEl });
      } else if (zone === "reglages") {
        ouvrirReglages();
      }
    }
  }
  for (const [, t] of touches) if (t.zone === "volant") deuxDoigtsVolant++;
  if (deuxDoigtsVolant >= 2) recentrer();
  majPedales(); majMasque(); envoyer(true);
}

function mouvementToucher(ev) {
  if (ev.target.closest("#reglages")) return;
  ev.preventDefault();
  for (const t of ev.changedTouches) {
    const s = touches.get(t.identifier);
    if (s && (s.zone === "gaz" || s.zone === "frein")) s.v = valeurPedale(s.el, t.clientX, t.clientY);
  }
  majPedales(); envoyer(true);
}

function finToucher(ev) {
  for (const t of ev.changedTouches) {
    const s = touches.get(t.identifier);
    if (!s) continue;
    if (s.zone === "bouton") {
      const n = (appuisBouton.get(s.el) || 1) - 1;
      appuisBouton.set(s.el, n);
      if (n <= 0) s.el.classList.remove("appui");
    }
    touches.delete(t.identifier);
  }
  majPedales(); majMasque(); envoyer(true);
}

app.addEventListener("touchstart", debutToucher, { passive: false });
app.addEventListener("touchmove", mouvementToucher, { passive: false });
app.addEventListener("touchend", finToucher);
app.addEventListener("touchcancel", finToucher);
document.addEventListener("gesturestart", (e) => e.preventDefault());

// To try on a computer: mouse = one finger.
if (!("ontouchstart" in window)) {
  const faux = (type) => (e) => {
    if (type !== "touchstart" && !(e.buttons & 1) && type === "touchmove") return;
    const t = { identifier: 1, clientX: e.clientX, clientY: e.clientY };
    const ev = { target: e.target, changedTouches: [t], preventDefault: () => {} };
    ({ touchstart: debutToucher, touchmove: mouvementToucher, touchend: finToucher })[type](ev);
  };
  app.addEventListener("mousedown", faux("touchstart"));
  app.addEventListener("mousemove", faux("touchmove"));
  addEventListener("mouseup", faux("touchend"));
}

// ------------------------------------------------------------------ connection
// Each socket has its own handlers: an event from an old socket is ignored.
// Watchdog: stuck connection (> 3 s) or no reply from the PC (> 3 s) -> reconnect.
// iOS pauses the page as soon as it goes to the background: we then close cleanly,
// and reconnect right away on return.
let ws = null, rtt = null, dernierEnvoi = 0, connecte = false;
let debutConnexion = 0, derniereReponse = 0, tentatives = 0, relance = null;
let dernierFerme = "", raisonRelance = "debut", remplace = false;

function etatLien(classe, texte) { $("point").className = classe; $("lien").textContent = texte; }

function fermerSocket(s, code, raison) {
  if (!s) return;
  s.onopen = s.onmessage = s.onclose = s.onerror = null;
  try { s.close(code, raison); } catch (e) { /* nothing */ }
}

function connecter() {
  clearTimeout(relance); relance = null;
  if (document.visibilityState === "hidden") return;   // we will resume on return
  fermerSocket(ws, 1000, "nouvelle");
  remplace = false; connecte = false; tentatives++;
  etatLien("attente", t("connecting"));
  debutConnexion = performance.now(); derniereReponse = debutConnexion;
  let s;
  try { s = new WebSocket(`${location.protocol === "https:" ? "wss" : "ws"}://${location.host}/ws`); }
  catch (e) { dernierFerme = "creation " + e; ws = null; planifier(1000); return; }
  ws = s;
  s.onopen = () => {
    if (s !== ws) return;
    connecte = true; derniereReponse = performance.now(); tentatives = 0;
    etatLien("", t("connected")); envoyer(true); envoyerDiag("ouvert"); raisonRelance = "";
  };
  s.onmessage = (m) => {
    if (s !== ws) return;
    derniereReponse = performance.now();
    let d; try { d = JSON.parse(m.data); } catch (e) { return; }
    if (d.t === "p") {
      const mesure = performance.now() - d.c;
      rtt = rtt === null ? mesure : rtt * 0.8 + mesure * 0.2;
      $("latence").textContent = `${Math.round(rtt)} ms`;
      s.send(JSON.stringify({ t: "r", ms: Math.round(rtt) }));
    } else if (d.t === "bonjour" && !d.manette) {
      $("avertissement").dataset.fixe = "1";
      $("avertissement").textContent = t("warn_no_gamepad");
    }
  };
  s.onclose = (e) => {
    if (s !== ws) return;
    connecte = false; ws = null;
    dernierFerme = `${e.code} ${e.reason || ""}`.trim();
    if (e.code === 4000) {   // another screen took control: we do not take it back on our own
      remplace = true;
      etatLien("hors", t("taken_over"));
      return;
    }
    etatLien("hors", t("disconnected")); raisonRelance = "ferme " + dernierFerme;
    planifier(tentatives < 3 ? 300 : 1000);
  };
  s.onerror = () => { /* onclose always follows */ };
}

function planifier(ms) { clearTimeout(relance); relance = setTimeout(connecter, ms); }

function reprendre(pourquoi) {   // on return to the foreground, or on request
  const t = performance.now();
  if (ws && ws.readyState === 1 && t - derniereReponse < 2500) return;
  if (ws && ws.readyState === 0 && t - debutConnexion < 6000) return;  // already in progress: let it finish
  raisonRelance = pourquoi;
  tentatives = 0; connecter();
}

setInterval(() => {   // watchdog
  if (document.visibilityState === "hidden" || remplace) return;
  const t = performance.now();
  if (!ws) { if (!relance) planifier(300); return; }
  if (ws.readyState === 0 && t - debutConnexion > 6000) { raisonRelance = "connexion bloquée"; connecter(); }
  else if (ws.readyState === 1 && t - derniereReponse > 3500) { raisonRelance = "PC muet"; connecter(); }
}, 500);


document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") {
    envoyerDiag("cache");
    fermerSocket(ws, 1000, "page cachee"); ws = null; connecte = false;
    etatLien("hors", t("paused"));
  } else {
    reprendre("retour");
  }
});
addEventListener("pageshow", () => reprendre("pageshow"));

function envoyer(force) {
  const t = performance.now();
  if (!connecte || !ws || ws.readyState !== 1) return;
  if (!force && t - dernierEnvoi < 8) return;  // at most ~120 messages per second
  if (ws.bufferedAmount > 2048) return;         // network saturated: skip, the next state will be enough
  dernierEnvoi = t;
  ws.send(`{"t":"e","d":${etat.d.toFixed(4)},"g":${etat.g.toFixed(3)},"f":${etat.f.toFixed(3)},"k":${etat.k}}`);
}

let tics = 0;
setInterval(() => {   // keeps the link alive even when the phone is still
  tics++;
  if (nbMesures && performance.now() - dernierT > 300) { etat.d = 0; sortieLissee = 0; }  // sensors silent: wheel at center
  envoyer(true);
}, 100);
setInterval(() => { if (connecte && ws) ws.send(JSON.stringify({ t: "p", c: performance.now() })); }, 1000);

// ------------------------------------------------------------------ diagnostics
// Every 2 s, the page tells the PC where it stands (read in journal/ on the PC).
let mesuresAvant = 0, ticsAvant = 0, tDiag = performance.now(), dernierG = [0, 0];
function envoyerDiag(motif) {
  const t = performance.now(), dt = Math.max(0.001, (t - tDiag) / 1000);
  const d = {
    t: "diag", motif, v: VERSION, vis: document.visibilityState,
    rs: ws ? ws.readyState : -1, essais: tentatives, ferme: dernierFerme, relance: raisonRelance,
    capteursHz: Math.round((nbMesures - mesuresAvant) / dt), minuterieHz: Math.round((tics - ticsAvant) / dt),
    gx: +dernierG[0].toFixed(2), gy: +dernierG[1].toFixed(2), absolu: Math.round(absolu),
    base: base === null ? null : base, decalage: Math.round(decalage), theta: Math.round(theta),
    d: +etat.d.toFixed(2), gaz: +etat.g.toFixed(2), frein: +etat.f.toFixed(2),
    gyro: aGyro, axe: axeGyro, signe: signeGyro,
    corrA: +correl(fen, 0).toFixed(2), corrB: +correl(fen, 1).toFixed(2), corrG: +correl(fen, 2).toFixed(2),
    gainA: fen.xx[0] ? +(fen.s[0] / fen.xx[0]).toFixed(2) : null, gainB: fen.xx[1] ? +(fen.s[1] / fen.xx[1]).toFixed(2) : null,
    gainG: fen.xx[2] ? +(fen.s[2] / fen.xx[2]).toFixed(2) : null,
    mouvements: fen.n, retardDeg: fen.ne ? +(fen.ecart / fen.ne).toFixed(1) : null, plat: aPlat, portrait: enPortrait, rtt: rtt === null ? null : Math.round(rtt),
    ecran: `${innerWidth}x${innerHeight}`, rot,
  };
  mesuresAvant = nbMesures; ticsAvant = tics; tDiag = t;
  Object.assign(fen, { n: 0, dd: 0, s: [0, 0, 0], xx: [0, 0, 0], ecart: 0, ne: 0 });
  if (connecte && ws && ws.readyState === 1) { try { ws.send(JSON.stringify(d)); return; } catch (e) { /* fallback */ } }
  try {   // link down: plain HTTPS request
    const q = new URLSearchParams(Object.entries(d).map(([k, v]) => [k, String(v)])).toString();
    fetch("/diag?" + q, { cache: "no-store", keepalive: true }).catch(() => {});
  } catch (e) { /* nothing */ }
}
setInterval(() => { if (document.visibilityState === "visible") envoyerDiag("periodique"); }, 2000);

// ------------------------------------------------------------------ display
// F1-style wheel: strip of 15 LEDs (5 green, 5 red, 5 blue) that follows the throttle,
// screen that shows the game, the latency and the angle.
const COUL_LED = ["#34D399", "#34D399", "#34D399", "#34D399", "#34D399", "#FF4D4F", "#FF4D4F", "#FF4D4F",
  "#FF4D4F", "#FF4D4F", "#5AA9FF", "#5AA9FF", "#5AA9FF", "#5AA9FF", "#5AA9FF"];
const LED_ETEINTE = "#1a1e24";
const leds = COUL_LED.map((c, i) => {
  const e = document.createElementNS("http://www.w3.org/2000/svg", "circle");
  e.setAttribute("cx", -70 + i * 10); e.setAttribute("cy", -67.5); e.setAttribute("r", 3.4);
  e.setAttribute("fill", LED_ETEINTE); $("leds").appendChild(e); return e;
});
const ecran = { dir: $("ecranDir"), lat: $("ecranLat"), point: $("ecranPoint"), latSrc: $("latence"), pointSrc: $("point") };
const COUL_POINT = { hors: "#FF4D4F", attente: "#F5B544" };
let dejaLed = -1, dejaDir = "", dejaLat = "", dejaPoint = null;
function majEcran() {
  const n = Math.round(etat.g * 15);
  if (n !== dejaLed) { leds.forEach((e, i) => e.setAttribute("fill", i < n ? COUL_LED[i] : LED_ETEINTE)); dejaLed = n; }
  const a = Math.round(etat.d * 90);
  const t = (a > 0 ? "+" : a < 0 ? "−" : "") + Math.abs(a) + "°";
  if (t !== dejaDir) { ecran.dir.textContent = t; dejaDir = t; }
  const l = ecran.latSrc.textContent;
  if (l !== dejaLat) { ecran.lat.textContent = l; dejaLat = l; }
  const p = ecran.pointSrc.className;
  if (p !== dejaPoint) { ecran.point.setAttribute("fill", COUL_POINT[p] || "#34D399"); dejaPoint = p; }
}

function dessiner() {
  $("roue").style.transform = `rotate(${(etat.d * 90).toFixed(1)}deg)`;
  majEcran();
  $("aiguille").style.left = `${50 + etat.d * 50}%`;
  $("gaz").firstElementChild.style.height = `${etat.g * 100}%`;
  $("frein").firstElementChild.style.height = `${etat.f * 100}%`;
  const av = $("avertissement");
  if (!av.dataset.fixe && performance.now() > finAvis) {
    av.textContent = aPlat ? t("warn_flat")
      : enPortrait ? t("warn_portrait") : "";
  }
  requestAnimationFrame(dessiner);
}

// ------------------------------------------------------------------ profiles and settings
function cleReglages() { return "volant.reglages." + profilCle; }

function appliquerProfil() {
  const p = profils[profilCle] || { nom: profilCle, boutons: [], reglages: DEFAUT };
  R = { ...DEFAUT, ...(p.reglages || {}) };
  try { Object.assign(R, JSON.parse(localStorage.getItem(cleReglages()) || "{}")); } catch (e) { /* nothing */ }
  $("nomProfil").textContent = p.nom;
  $("ecranJeu").textContent = p.court || p.nom;
  $("pourProfil").textContent = "· " + p.nom;
  // Each button goes to its place: left column, right column or bottom console
  // (a divider between two groups in the console).
  const cibles = { gauche: $("colGauche"), droite: $("colDroite"), console: $("boutons") };
  for (const c of Object.values(cibles)) c.innerHTML = "";
  appuisBouton.clear();
  let famille = null;
  for (const b of p.boutons || []) {
    const i = PAD.indexOf(b.pad);
    if (i < 0) continue;
    const place = cibles[b.place] ? b.place : "console";
    if (place === "console") {
      if (famille !== null && b.groupe !== famille) {
        const s = document.createElement("span"); s.className = "cloison"; cibles.console.appendChild(s);
      }
      famille = b.groupe;
    }
    const el = document.createElement("button");
    const nomBouton = b["label_" + LANG] || b.label;
    el.className = "touche"; el.dataset.bit = i; el.setAttribute("aria-label", nomBouton);
    const ico = b.ico && typeof icone === "function" ? icone(b.ico) : "";
    if (ico) el.innerHTML = ico;
    if (!ico || place === "gauche") {
      const s = document.createElement("small"); s.textContent = nomBouton; el.appendChild(s);
    }
    cibles[place].appendChild(el);
  }
  majMasque();
  remplirReglages();
}

function remplirReglages() {
  for (const k of ["angleMax", "zoneMorte", "courbe", "lissage"]) $(k).value = R[k];
  $("inverser").checked = inverser;
  $("vAngle").textContent = R.angleMax;
  $("vZone").textContent = (R.zoneMorte * 100).toFixed(1);
  $("vCourbe").textContent = Number(R.courbe).toFixed(2);
  $("vLissage").textContent = Number(R.lissage).toFixed(2);
  $("infoCapteurs").textContent = t("sensors_line", {
    sensors: nbMesures ? t("sensors_ok") : t("sensors_none"),
    gyro: aGyro ? t("yes") : t("no"),
    axis: axeGyro ? axeGyro + (signeGyro > 0 ? " +" : " −") : t("learning"),
    rtt: rtt === null ? "?" : Math.round(rtt) + " ms"
  });
}

function sauver() {
  localStorage.setItem(cleReglages(), JSON.stringify(R));
  localStorage.setItem("volant.inverser", inverser ? "1" : "0");
}

for (const k of ["angleMax", "zoneMorte", "courbe", "lissage"]) {
  $(k).addEventListener("input", () => { R[k] = Number($(k).value); sauver(); remplirReglages(); });
}
$("inverser").addEventListener("change", () => { inverser = $("inverser").checked; sauver(); });
$("choixProfil").addEventListener("change", () => {
  profilCle = $("choixProfil").value; localStorage.setItem("volant.profil", profilCle); appliquerProfil();
});
$("btnRecentrer").addEventListener("click", recentrer);
$("btnRetourner").addEventListener("click", () => {
  retourne = !retourne; localStorage.setItem("volant.retourne", retourne ? "1" : "0"); miseEnPage();
});
$("btnDefaut").addEventListener("click", () => { localStorage.removeItem(cleReglages()); appliquerProfil(); });
$("btnFermer").addEventListener("click", () => $("reglages").classList.add("cache"));

function ouvrirReglages() { remplirReglages(); $("reglages").classList.remove("cache"); }

async function chargerProfils() {
  try { profils = await (await fetch("/profils.json", { cache: "no-store" })).json(); } catch (e) { profils = {}; }
  if (!profils[profilCle]) profilCle = Object.keys(profils)[0] || "beamng";
  const sel = $("choixProfil"); sel.innerHTML = "";
  for (const [k, p] of Object.entries(profils)) {
    const o = document.createElement("option"); o.value = k; o.textContent = p.nom; sel.appendChild(o);
  }
  sel.value = profilCle;
  appliquerProfil();
}

// ------------------------------------------------------------------ keep screen awake
let verrou = null;
async function garderEcran() {
  try { if ("wakeLock" in navigator) { verrou = await navigator.wakeLock.request("screen"); return; } } catch (e) { /* fallback */ }
  // Fallback (older iOS): a muted looping video prevents the screen from sleeping.
  let v = document.getElementById("veille");
  if (!v) {
    v = document.createElement("video"); v.id = "veille";
    v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute("playsinline", "");
    v.style.cssText = "position:fixed;width:1px;height:1px;opacity:0;pointer-events:none";
    v.src = "/veille.mp4"; document.body.appendChild(v);
  }
  v.play().catch(() => {});
}
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") garderEcran(); });

// ------------------------------------------------------------------ start
$("btnDemarrer").addEventListener("click", async () => {
  const info = $("infoDemarrage");
  haptique();
  try {
    if (typeof DeviceMotionEvent !== "undefined" && typeof DeviceMotionEvent.requestPermission === "function") {
      const r = await DeviceMotionEvent.requestPermission();
      if (r !== "granted") { info.textContent = t("err_denied"); return; }
    }
  } catch (e) {
    info.textContent = t("err_unavailable", { err: e }); return;
  }
  if (!window.isSecureContext) info.textContent = t("warn_insecure");
  addEventListener("devicemotion", surMouvement);
  garderEcran();
  $("demarrage").classList.add("cache");
  setTimeout(() => { if (!nbMesures) {
    $("avertissement").dataset.fixe = "1";
    $("avertissement").textContent = t("warn_no_sensors");
  } }, 1500);
  setTimeout(miseEnPage, 400);
});

$("version").textContent = "v" + VERSION;
if (typeof icone === "function") $("btnReglages").innerHTML = icone("reglages");
else $("btnReglages").textContent = "⚙";
miseEnPage();
chargerProfils();
connecter();
requestAnimationFrame(dessiner);
