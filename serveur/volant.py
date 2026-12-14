"""Phone Steering Wheel (Volant téléphone): PC server.

Serves the phone page over HTTPS, receives the wheel state over WebSocket (wss)
and copies it to a virtual Xbox 360 controller (ViGEmBus, through vgamepad).

Start with: 2_START.bat (or .venv\\Scripts\\python.exe serveur\\volant.py)

Ports:
  8443  HTTPS + WebSocket: the wheel page (https://<PC>:8443)
  8080  plain HTTP: home page to install the certificate on the iPhone

Design kept open for later (Android, other games, other controllers):
  - the protocol (short JSON messages) depends on neither the phone nor the game;
  - the controller output is isolated in the Sortie class;
  - game profiles are JSON files in profils/.
"""

from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import html
import ipaddress
import json
import math
import os
import socket
import ssl
import struct
import sys
import time
import webbrowser
import zlib
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PAGE = RACINE / "page"
PROFILS = RACINE / "profils"
CERTS = RACINE / "certs"
JOURNAUX = RACINE / "journal"

# --------------------------------------------------------------------------- #
# Languages: English by default, French if the user is French
#   - console: Windows display language
#   - HTML pages: Accept-Language header of the request
# --------------------------------------------------------------------------- #

NOM_CA = "Phone Steering Wheel - local CA"  # name of the local CA certificate

TEXTES = {
    "en": {
        "app": "Phone Steering Wheel",
        "ap_desc": "Phone Steering Wheel: PC server",
        "ap_port": "HTTPS port of the wheel",
        "ap_http": "HTTP port of the setup page",
        "ap_nobrowser": "do not open the QR code page",
        "stop": "Stopped.",
        "bad_profile": "Unreadable profile {nom}: {err}",
        "not_found": "not found",
        "phone_on": "Phone connected ({adr})",
        "phone_off": "Phone disconnected: everything back to neutral",
        "no_news": "No news from the phone: everything back to neutral",
        "status": "{hz:4.0f} msg/s | round trip {rtt:>7} | steering {d:+.2f} throttle {g:.2f} brake {f:.2f} buttons {k:05x}",
        "pad_ok": "Virtual Xbox 360 controller: OK",
        "pad_ko": "Virtual Xbox 360 controller: MISSING",
        "pad_fix": "({err}) -> run 1_INSTALL.bat again",
        "first_time": "First time (certificate)",
        "wheel": "Wheel",
        "or": "or",
        "page_opens": "A page with two QR codes opens on the PC: scan it with the phone.",
        "how_stop": "To stop: close this window (or press Ctrl+C).",
        "log_dir": "Diagnostic log",
        "setup_title": "Phone Steering Wheel - setup",
        "setup_h": "Phone Steering Wheel: first setup",
        "setup_once": "Do this <b>only once</b> on the iPhone, in Safari.",
        "setup_1": "1. Download the certificate",
        "setup_1b": "Safari asks if it can download a profile: tap <b>Allow</b>.",
        "setup_2": "Open <b>Settings</b> → <b>Profile Downloaded</b> (at the top) → <b>Install</b>.",
        "setup_3": "<b>Settings → General → About → Certificate Trust Settings</b> (at the very bottom) →\nturn on <b>{ca}</b>.",
        "setup_4": "2. Open the wheel",
        "setup_5": "In the wheel page: tap Share → <b>Add to Home Screen</b>, to get it full screen.",
        "setup_addr": "Wheel address",
        "pc_title": "Phone Steering Wheel - scan me",
        "pad_ok_html": "Virtual Xbox 360 controller: ready",
        "pad_ko_html": "Virtual controller missing: run <b>1_INSTALL.bat</b> again ({err})",
        "pc_intro": "Open the <b>camera</b> on your phone and point it at a code. Tap the yellow link that appears.",
        "card1_t": "1. First time only",
        "card1_p": "Install the certificate (only once per phone). Follow the page that opens.",
        "card2_t": "2. Play",
        "card2_p": "Open the wheel, turn the phone sideways, tap <b>Start</b>.",
        "or_type": "or type:",
        "pc_foot": "The phone and the PC must be on the <b>same Wi-Fi</b>. Keep the black window open while you play.",
    },
    "fr": {
        "app": "Volant téléphone",
        "ap_desc": "Volant téléphone : serveur PC",
        "ap_port": "port HTTPS du volant",
        "ap_http": "port HTTP de la page d'installation",
        "ap_nobrowser": "ne pas ouvrir la page des QR codes",
        "stop": "Arrêt.",
        "bad_profile": "Profil illisible {nom} : {err}",
        "not_found": "introuvable",
        "phone_on": "Téléphone connecté ({adr})",
        "phone_off": "Téléphone déconnecté : tout au neutre",
        "no_news": "Plus de nouvelles du téléphone : tout au neutre",
        "status": "{hz:4.0f} msg/s | aller-retour {rtt:>7} | direction {d:+.2f} gaz {g:.2f} frein {f:.2f} boutons {k:05x}",
        "pad_ok": "Manette Xbox 360 virtuelle : OK",
        "pad_ko": "Manette Xbox 360 virtuelle : ABSENTE",
        "pad_fix": "({err}) -> relance 1_INSTALL.bat",
        "first_time": "Première fois (certificat)",
        "wheel": "Volant",
        "or": "ou",
        "page_opens": "Une page avec deux QR codes s'ouvre sur le PC : scanne-la avec le téléphone.",
        "how_stop": "Pour arrêter : ferme cette fenêtre (ou Ctrl+C).",
        "log_dir": "Journal de diagnostic",
        "setup_title": "Volant - installation",
        "setup_h": "Volant : première installation",
        "setup_once": "À faire <b>une seule fois</b> sur l'iPhone, dans Safari.",
        "setup_1": "1. Télécharger le certificat",
        "setup_1b": "Safari demande d'autoriser le téléchargement du profil : <b>Autoriser</b>.",
        "setup_2": "Ouvrir <b>Réglages</b> → <b>Profil téléchargé</b> (en haut) → <b>Installer</b>.",
        "setup_3": "<b>Réglages → Général → Informations → Réglages des certificats</b> (tout en bas) →\nactiver <b>{ca}</b>.",
        "setup_4": "2. Ouvrir le volant",
        "setup_5": "Dans le volant : bouton Partager → <b>Sur l'écran d'accueil</b>, pour l'avoir en plein écran.",
        "setup_addr": "Adresse du volant",
        "pc_title": "Volant - à scanner",
        "pad_ok_html": "Manette Xbox 360 virtuelle : prête",
        "pad_ko_html": "Manette virtuelle absente : relance <b>1_INSTALL.bat</b> ({err})",
        "pc_intro": "Ouvre l'<b>appareil photo</b> de ton téléphone et vise un code. Touche le lien jaune qui apparaît.",
        "card1_t": "1. La première fois",
        "card1_p": "Installe le certificat (une seule fois par téléphone). Suis la page qui s'ouvre.",
        "card2_t": "2. Pour jouer",
        "card2_p": "Ouvre le volant, mets le téléphone en paysage, touche <b>Démarrer</b>.",
        "or_type": "ou tape :",
        "pc_foot": "Le téléphone et le PC doivent être sur le <b>même Wi-Fi</b>. Laisse la fenêtre noire ouverte pendant que tu joues.",
    },
    "es": {
        "app": "Volante del móvil",
        "setup_title": "Volante del móvil - configuración",
        "setup_h": "Volante del móvil: primera configuración",
        "setup_once": "Haz esto <b>solo una vez</b> en el iPhone, en Safari.",
        "setup_1": "1. Descargar el certificado",
        "setup_1b": "Safari pregunta si puede descargar un perfil: toca <b>Permitir</b>.",
        "setup_2": "Abre <b>Ajustes</b> → <b>Perfil descargado</b> (arriba) → <b>Instalar</b>.",
        "setup_3": "<b>Ajustes → General → Información → Ajustes de confianza de certificados</b> (al final del todo) →\nactiva <b>{ca}</b>.",
        "setup_4": "2. Abrir el volante",
        "setup_5": "En la página del volante: toca Compartir → <b>Añadir a pantalla de inicio</b>, para tenerlo a pantalla completa.",
        "setup_addr": "Dirección del volante",
        "pc_title": "Volante del móvil - escanéame",
        "pad_ok_html": "Mando Xbox 360 virtual: listo",
        "pad_ko_html": "Falta el mando virtual: vuelve a ejecutar <b>1_INSTALL.bat</b> ({err})",
        "pc_intro": "Abre la <b>cámara</b> del móvil y apunta a un código. Toca el enlace amarillo que aparece.",
        "card1_t": "1. Solo la primera vez (1. First time only)",
        "card1_p": "Instala el certificado (solo una vez por móvil). Sigue la página que se abre.",
        "card2_t": "2. Jugar (2. Play)",
        "card2_p": "Abre el volante, pon el móvil en horizontal y toca <b>Iniciar</b>.",
        "or_type": "o escribe:",
        "pc_foot": "El móvil y el PC deben estar en la <b>misma red Wi-Fi</b>. Mantén abierta la ventana negra mientras juegas.",
    },
    "it": {
        "app": "Volante del telefono",
        "setup_title": "Volante del telefono - configurazione",
        "setup_h": "Volante del telefono: prima configurazione",
        "setup_once": "Da fare <b>una sola volta</b> sull'iPhone, in Safari.",
        "setup_1": "1. Scarica il certificato",
        "setup_1b": "Safari chiede se può scaricare un profilo: tocca <b>Consenti</b>.",
        "setup_2": "Apri <b>Impostazioni</b> → <b>Profilo scaricato</b> (in alto) → <b>Installa</b>.",
        "setup_3": "<b>Impostazioni → Generali → Info → Impostazioni fiducia certificati</b> (in fondo) →\nattiva <b>{ca}</b>.",
        "setup_4": "2. Apri il volante",
        "setup_5": "Nella pagina del volante: tocca Condividi → <b>Aggiungi alla schermata Home</b>, per averlo a schermo intero.",
        "setup_addr": "Indirizzo del volante",
        "pc_title": "Volante del telefono - inquadrami",
        "pad_ok_html": "Controller Xbox 360 virtuale: pronto",
        "pad_ko_html": "Controller virtuale mancante: esegui di nuovo <b>1_INSTALL.bat</b> ({err})",
        "pc_intro": "Apri la <b>fotocamera</b> del telefono e inquadra un codice. Tocca il link giallo che compare.",
        "card1_t": "1. Solo la prima volta (1. First time only)",
        "card1_p": "Installa il certificato (una sola volta per telefono). Segui la pagina che si apre.",
        "card2_t": "2. Gioca (2. Play)",
        "card2_p": "Apri il volante, metti il telefono in orizzontale e tocca <b>Avvia</b>.",
        "or_type": "oppure digita:",
        "pc_foot": "Il telefono e il PC devono essere sulla <b>stessa rete Wi-Fi</b>. Tieni aperta la finestra nera mentre giochi.",
    },
    "pt": {
        "app": "Volante no celular",
        "setup_title": "Volante no celular - configuração",
        "setup_h": "Volante no celular: primeira configuração",
        "setup_once": "Faça isto <b>só uma vez</b> no iPhone, no Safari.",
        "setup_1": "1. Baixar o certificado",
        "setup_1b": "O Safari pergunta se pode baixar um perfil: toque em <b>Permitir</b>.",
        "setup_2": "Abra <b>Ajustes</b> → <b>Perfil Baixado</b> (no topo) → <b>Instalar</b>.",
        "setup_3": "<b>Ajustes → Geral → Sobre → Ajustes de Confiança de Certificado</b> (Certificate Trust Settings, bem no fim) →\native <b>{ca}</b>.",
        "setup_4": "2. Abrir o volante",
        "setup_5": "Na página do volante: toque em Compartilhar → <b>Adicionar à Tela de Início</b>, para usar em tela cheia.",
        "setup_addr": "Endereço do volante",
        "pc_title": "Volante no celular - escaneie",
        "pad_ok_html": "Controle Xbox 360 virtual: pronto",
        "pad_ko_html": "Controle virtual ausente: execute <b>1_INSTALL.bat</b> de novo ({err})",
        "pc_intro": "Abra a <b>câmera</b> do celular e aponte para um código. Toque no link amarelo que aparece.",
        "card1_t": "1. Só na primeira vez (1. First time only)",
        "card1_p": "Instale o certificado (só uma vez por celular). Siga a página que abrir.",
        "card2_t": "2. Jogar (2. Play)",
        "card2_p": "Abra o volante, deixe o celular na horizontal e toque em <b>Iniciar</b>.",
        "or_type": "ou digite:",
        "pc_foot": "O celular e o PC precisam estar na <b>mesma rede Wi-Fi</b>. Mantenha a janela preta aberta enquanto joga.",
    },
    "de": {
        "app": "Handy-Lenkrad",
        "setup_title": "Handy-Lenkrad - Einrichtung",
        "setup_h": "Handy-Lenkrad: Ersteinrichtung",
        "setup_once": "Nur <b>einmal</b> auf dem iPhone in Safari durchführen.",
        "setup_1": "1. Zertifikat laden",
        "setup_1b": "Safari fragt, ob ein Profil geladen werden darf: tippe auf <b>Erlauben</b>.",
        "setup_2": "Öffne <b>Einstellungen</b> → <b>Profil geladen</b> (ganz oben) → <b>Installieren</b>.",
        "setup_3": "<b>Einstellungen → Allgemein → Info → Zertifikatsvertrauenseinstellungen</b> (ganz unten) →\naktiviere <b>{ca}</b>.",
        "setup_4": "2. Lenkrad öffnen",
        "setup_5": "Auf der Lenkrad-Seite: tippe auf Teilen → <b>Zum Home-Bildschirm</b>, um es im Vollbild zu nutzen.",
        "setup_addr": "Adresse des Lenkrads",
        "pc_title": "Handy-Lenkrad - bitte scannen",
        "pad_ok_html": "Virtueller Xbox-360-Controller: bereit",
        "pad_ko_html": "Virtueller Controller fehlt: starte <b>1_INSTALL.bat</b> erneut ({err})",
        "pc_intro": "Öffne die <b>Kamera</b> deines Handys und richte sie auf einen Code. Tippe auf den gelben Link, der erscheint.",
        "card1_t": "1. Nur beim ersten Mal (1. First time only)",
        "card1_p": "Installiere das Zertifikat (nur einmal pro Handy). Folge der Seite, die sich öffnet.",
        "card2_t": "2. Spielen (2. Play)",
        "card2_p": "Öffne das Lenkrad, halte das Handy quer und tippe auf <b>Start</b>.",
        "or_type": "oder tippe:",
        "pc_foot": "Handy und PC müssen im <b>selben WLAN</b> sein. Lass das schwarze Fenster beim Spielen geöffnet.",
    },
    "ar": {
        "app": "مقود الهاتف",
        "setup_title": "مقود الهاتف - الإعداد",
        "setup_h": "مقود الهاتف: الإعداد الأول",
        "setup_once": "نفّذ هذا <b>مرة واحدة فقط</b> على الآيفون، في Safari.",
        "setup_1": "1. تنزيل الشهادة",
        "setup_1b": "يسأل Safari إن كان يمكنه تنزيل ملف تعريف: اضغط <b>سماح</b> (Allow).",
        "setup_2": "افتح <b>الإعدادات</b> (Settings) ← <b>تم تنزيل الملف الشخصي</b> (Profile Downloaded، في الأعلى) ← <b>تثبيت</b> (Install).",
        "setup_3": "<b>الإعدادات ← عام ← حول ← إعدادات الثقة في الشهادة</b> (Settings → General → About → Certificate Trust Settings، في أسفل الصفحة) ←\nفعّل <b>{ca}</b>.",
        "setup_4": "2. فتح المقود",
        "setup_5": "في صفحة المقود: اضغط مشاركة (Share) ← <b>إضافة إلى الشاشة الرئيسية</b> (Add to Home Screen) لتشغيله بملء الشاشة.",
        "setup_addr": "عنوان المقود",
        "pc_title": "مقود الهاتف - امسحني ضوئيًا",
        "pad_ok_html": "وحدة تحكم Xbox 360 الافتراضية: جاهزة",
        "pad_ko_html": "وحدة التحكم الافتراضية غير موجودة: شغّل <b>1_INSTALL.bat</b> من جديد ({err})",
        "pc_intro": "افتح <b>الكاميرا</b> في هاتفك ووجّهها إلى أحد الرمزين. اضغط على الرابط الأصفر الذي يظهر.",
        "card1_t": "1. أول مرة فقط (1. First time only)",
        "card1_p": "ثبّت الشهادة (مرة واحدة لكل هاتف). اتبع الصفحة التي ستُفتح.",
        "card2_t": "2. العب (2. Play)",
        "card2_p": "افتح المقود، وأمسك الهاتف بالعرض، ثم اضغط <b>ابدأ</b>.",
        "or_type": "أو اكتب:",
        "pc_foot": "يجب أن يكون الهاتف والكمبيوتر على <b>شبكة Wi-Fi نفسها</b>. أبقِ النافذة السوداء مفتوحة أثناء اللعب.",
    },
    "hi": {
        "app": "फ़ोन स्टीयरिंग व्हील",
        "setup_title": "फ़ोन स्टीयरिंग व्हील - सेटअप",
        "setup_h": "फ़ोन स्टीयरिंग व्हील: पहला सेटअप",
        "setup_once": "यह iPhone पर Safari में <b>सिर्फ़ एक बार</b> करें।",
        "setup_1": "1. सर्टिफ़िकेट डाउनलोड करें",
        "setup_1b": "Safari पूछता है कि क्या प्रोफ़ाइल डाउनलोड कर सकता है: <b>अनुमति दें</b> (Allow) पर टैप करें।",
        "setup_2": "<b>सेटिंग</b> (Settings) खोलें → <b>प्रोफ़ाइल डाउनलोड हुई</b> (Profile Downloaded, सबसे ऊपर) → <b>इंस्टॉल करें</b> (Install)।",
        "setup_3": "<b>सेटिंग → सामान्य → के बारे में → सर्टिफ़िकेट ट्रस्ट सेटिंग</b> (Settings → General → About → Certificate Trust Settings, सबसे नीचे) →\n<b>{ca}</b> चालू करें।",
        "setup_4": "2. स्टीयरिंग व्हील खोलें",
        "setup_5": "स्टीयरिंग व्हील के पेज पर: शेयर करें (Share) → <b>होम स्क्रीन में जोड़ें</b> (Add to Home Screen) पर टैप करें, ताकि यह फ़ुल स्क्रीन में खुले।",
        "setup_addr": "स्टीयरिंग व्हील का पता",
        "pc_title": "फ़ोन स्टीयरिंग व्हील - मुझे स्कैन करें",
        "pad_ok_html": "वर्चुअल Xbox 360 कंट्रोलर: तैयार",
        "pad_ko_html": "वर्चुअल कंट्रोलर नहीं मिला: <b>1_INSTALL.bat</b> फिर से चलाएँ ({err})",
        "pc_intro": "अपने फ़ोन का <b>कैमरा</b> खोलें और किसी कोड पर रखें। दिखने वाले पीले लिंक पर टैप करें।",
        "card1_t": "1. सिर्फ़ पहली बार (1. First time only)",
        "card1_p": "सर्टिफ़िकेट इंस्टॉल करें (हर फ़ोन पर सिर्फ़ एक बार)। खुलने वाले पेज के निर्देश मानें।",
        "card2_t": "2. खेलें (2. Play)",
        "card2_p": "स्टीयरिंग व्हील खोलें, फ़ोन को आड़ा करें और <b>शुरू करें</b> पर टैप करें।",
        "or_type": "या लिखें:",
        "pc_foot": "फ़ोन और PC <b>एक ही Wi-Fi</b> पर होने चाहिए। खेलते समय काली विंडो खुली रखें।",
    },
    "zh": {
        "app": "手机方向盘",
        "setup_title": "手机方向盘 - 设置",
        "setup_h": "手机方向盘：首次设置",
        "setup_once": "只需在 iPhone 的 Safari 中操作<b>一次</b>。",
        "setup_1": "1. 下载证书",
        "setup_1b": "Safari 会询问是否允许下载描述文件：点按<b>允许</b>。",
        "setup_2": "打开<b>设置</b> → <b>已下载描述文件</b>（在最上方）→ <b>安装</b>。",
        "setup_3": "<b>设置 → 通用 → 关于本机 → 证书信任设置</b>（在最底部）→\n打开 <b>{ca}</b>。",
        "setup_4": "2. 打开方向盘",
        "setup_5": "在方向盘页面中：点按分享 → <b>添加到主屏幕</b>，即可全屏使用。",
        "setup_addr": "方向盘地址",
        "pc_title": "手机方向盘 - 请扫描",
        "pad_ok_html": "虚拟 Xbox 360 手柄：已就绪",
        "pad_ko_html": "缺少虚拟手柄：请重新运行 <b>1_INSTALL.bat</b>（{err}）",
        "pc_intro": "打开手机的<b>相机</b>，对准其中一个二维码，点按出现的黄色链接。",
        "card1_t": "1. 仅首次需要（1. First time only）",
        "card1_p": "安装证书（每部手机只需一次）。按打开的页面操作。",
        "card2_t": "2. 开始游戏（2. Play）",
        "card2_p": "打开方向盘，横向握持手机，点按<b>开始</b>。",
        "or_type": "或输入：",
        "pc_foot": "手机和电脑必须连接<b>同一个 Wi-Fi</b>。游戏时请保持黑色窗口打开。",
    },
    "ja": {
        "app": "スマホハンドル",
        "setup_title": "スマホハンドル - セットアップ",
        "setup_h": "スマホハンドル: 初回セットアップ",
        "setup_once": "iPhoneのSafariで<b>一度だけ</b>行ってください。",
        "setup_1": "1. 証明書をダウンロード",
        "setup_1b": "Safariがプロファイルのダウンロードを確認します。<b>許可</b>をタップしてください。",
        "setup_2": "<b>設定</b>を開く → <b>プロファイルがダウンロードされました</b>（上部）→ <b>インストール</b>。",
        "setup_3": "<b>設定 → 一般 → 情報 → 証明書信頼設定</b>（一番下）→\n<b>{ca}</b> をオンにします。",
        "setup_4": "2. ハンドルを開く",
        "setup_5": "ハンドルのページで、共有 → <b>ホーム画面に追加</b>をタップすると、全画面で使えます。",
        "setup_addr": "ハンドルのアドレス",
        "pc_title": "スマホハンドル - スキャンしてください",
        "pad_ok_html": "仮想Xbox 360コントローラー: 準備完了",
        "pad_ko_html": "仮想コントローラーがありません。<b>1_INSTALL.bat</b>をもう一度実行してください（{err}）",
        "pc_intro": "スマホの<b>カメラ</b>を開き、コードに向けてください。表示される黄色いリンクをタップします。",
        "card1_t": "1. 初回のみ (1. First time only)",
        "card1_p": "証明書をインストールします（スマホごとに一度だけ）。開いたページの手順に従ってください。",
        "card2_t": "2. プレイ (2. Play)",
        "card2_p": "ハンドルを開き、スマホを横向きにして<b>スタート</b>をタップします。",
        "or_type": "または入力:",
        "pc_foot": "スマホとPCは<b>同じWi-Fi</b>に接続してください。プレイ中は黒いウィンドウを開いたままにしてください。",
    },
}


def langue_windows() -> str:
    """'fr' if the Windows interface is French, else 'en' (safe fallback: 'en')."""
    try:
        import ctypes
        return "fr" if ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF == 0x0C else "en"
    except Exception:  # noqa: BLE001 (not Windows, call not possible, etc.)
        return "en"


def langue_requete(accept_language: str | None) -> str:
    """Language of the HTML pages from the Accept-Language header: the best q-weighted tag,
    matched on its primary subtag ('pt-BR' -> 'pt'); 'en' if it is not one of the supported ones."""
    try:
        meilleur, lang = -1.0, "en"
        for rang, morceau in enumerate((accept_language or "").split(",")):
            tag, _, q = morceau.strip().partition(";")
            tag = tag.strip().lower()
            if not tag or tag == "*":
                continue
            poids = 1.0
            if q.strip().startswith("q="):
                try:
                    poids = float(q.strip()[2:])
                except ValueError:
                    poids = 0.0
            poids -= rang * 1e-6  # on equal weight, the first in the list wins
            if poids > meilleur and poids > 0:
                primaire = tag.replace("_", "-").split("-")[0]
                meilleur, lang = poids, (primaire if primaire in TEXTES else "en")
        return lang
    except Exception:  # noqa: BLE001
        return "en"


LANGUE = langue_windows()  # console language


def t(cle: str, lang: str | None = None, **kw) -> str:
    """Text `cle` in the requested language (console language by default)."""
    texte = TEXTES.get(lang or LANGUE, TEXTES["en"]).get(cle) or TEXTES["en"][cle]
    return texte.format(**kw) if kw else texte



def nettoyer_journaux(jours: int = 7) -> None:
    """Delete logs older than `jours` days (they grow by about 1 MB per hour of play)."""
    limite = time.time() - jours * 86400
    for f in JOURNAUX.glob("volant_*.log"):
        try:
            if f.stat().st_mtime < limite:
                f.unlink()
        except OSError:
            pass


def journal(texte: str) -> None:
    """Timestamped line in journal/volant_YYYY-MM-DD.log (diagnostics, read afterwards)."""
    try:
        JOURNAUX.mkdir(exist_ok=True)
        maintenant = dt.datetime.now()
        f = JOURNAUX / f"volant_{maintenant:%Y-%m-%d}.log"
        with f.open("a", encoding="utf-8") as h:
            h.write(f"{maintenant:%H:%M:%S.%f}"[:-3] + " " + texte + "\n")
    except Exception:  # noqa: BLE001 (a log must never bring the server down)
        pass

# The driver is installed separately: vgamepad must never run its own installer.
os.environ.setdefault("VGAMEPAD_SKIP_VIGEMBUS_INSTALL", "true")

import websockets.exceptions  # noqa: E402
from websockets.asyncio.server import serve  # noqa: E402
from websockets.datastructures import Headers  # noqa: E402
from websockets.http11 import Response  # noqa: E402

# --------------------------------------------------------------------------- #
# Controller output
# --------------------------------------------------------------------------- #

# Order of the buttons in the mask sent by the page (bit i = PAD[i]).
PAD = ["A", "B", "X", "Y", "LB", "RB", "BACK", "START", "LS", "RS",
       "HAUT", "BAS", "GAUCHE", "DROITE"]
# XUSB bits (Xbox 360 controller).
XUSB = {"HAUT": 0x0001, "BAS": 0x0002, "GAUCHE": 0x0004, "DROITE": 0x0008,
        "START": 0x0010, "BACK": 0x0020, "LS": 0x0040, "RS": 0x0080,
        "LB": 0x0100, "RB": 0x0200, "A": 0x1000, "B": 0x2000, "X": 0x4000, "Y": 0x8000}
XUSB_PAR_BIT = [XUSB[n] for n in PAD]


def masque_vers_xusb(masque: int) -> int:
    w = 0
    for i, bit in enumerate(XUSB_PAR_BIT):
        if masque >> i & 1:
            w |= bit
    return w


class Sortie:
    """Virtual Xbox 360 controller. If the driver is missing, the server still runs."""

    def __init__(self) -> None:
        self.pad = None
        self.erreur = ""
        try:
            import vgamepad as vg
            self.pad = vg.VX360Gamepad()
            self.neutre()
        except Exception as e:  # ViGEmBus driver missing, etc.
            self.erreur = str(e) or e.__class__.__name__

    @property
    def ok(self) -> bool:
        return self.pad is not None

    def appliquer(self, direction: float, gaz: float, frein: float, masque: int) -> None:
        if not self.pad:
            return
        d = max(-1.0, min(1.0, direction))
        self.pad.left_joystick_float(x_value_float=d, y_value_float=0.0)
        self.pad.right_trigger_float(value_float=max(0.0, min(1.0, gaz)))
        self.pad.left_trigger_float(value_float=max(0.0, min(1.0, frein)))
        self.pad.report.wButtons = masque_vers_xusb(masque)
        self.pad.update()

    def neutre(self) -> None:
        if self.pad:
            self.pad.reset()
            self.pad.update()


# --------------------------------------------------------------------------- #
# Certificates (local CA + server certificate)
# --------------------------------------------------------------------------- #

def adresses_locales() -> list[str]:
    ips: set[str] = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("192.0.2.1", 9))  # no packet is sent
        ips.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    try:
        for ip in socket.gethostbyname_ex(socket.gethostname())[2]:
            ips.add(ip)
    except OSError:
        pass
    return sorted(ip for ip in ips if not ip.startswith(("127.", "169.254.")))


def nom_local() -> str:
    return socket.gethostname().lower() + ".local"


def preparer_certificats() -> tuple[Path, Path, Path]:
    """Create the CA (once) and remake the server certificate if the IP changed."""
    global NOM_CA
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID

    CERTS.mkdir(exist_ok=True)
    ca_cle_f, ca_cert_f = CERTS / "autorite.key", CERTS / "autorite.cer"
    srv_cle_f, srv_cert_f = CERTS / "serveur.key", CERTS / "serveur.pem"
    maintenant = dt.datetime.now(dt.timezone.utc)

    if not (ca_cle_f.exists() and ca_cert_f.exists()):
        cle = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        nom = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, NOM_CA)])
        cert = (x509.CertificateBuilder().subject_name(nom).issuer_name(nom)
                .public_key(cle.public_key()).serial_number(x509.random_serial_number())
                .not_valid_before(maintenant - dt.timedelta(days=1))
                .not_valid_after(maintenant + dt.timedelta(days=3650))
                .add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True)
                .add_extension(x509.KeyUsage(digital_signature=True, key_cert_sign=True, crl_sign=True,
                                             content_commitment=False, key_encipherment=False,
                                             data_encipherment=False, key_agreement=False,
                                             encipher_only=False, decipher_only=False), critical=True)
                .add_extension(x509.SubjectKeyIdentifier.from_public_key(cle.public_key()), critical=False)
                .sign(cle, hashes.SHA256()))
        ca_cle_f.write_bytes(cle.private_bytes(serialization.Encoding.PEM,
                                               serialization.PrivateFormat.TraditionalOpenSSL,
                                               serialization.NoEncryption()))
        ca_cert_f.write_bytes(cert.public_bytes(serialization.Encoding.DER))

    ca_cle = serialization.load_pem_private_key(ca_cle_f.read_bytes(), password=None)
    ca_cert = x509.load_der_x509_certificate(ca_cert_f.read_bytes())
    # a CA created earlier keeps its old name: the page must show the real one
    try:
        NOM_CA = ca_cert.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value
    except Exception:  # noqa: BLE001
        pass

    ips = adresses_locales()
    noms = [nom_local(), "localhost"]
    voulu = set(ips) | {"127.0.0.1"}

    refaire = True
    if srv_cert_f.exists() and srv_cle_f.exists():
        try:
            c = x509.load_pem_x509_certificate(srv_cert_f.read_bytes())
            san = c.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
            deja = {str(i) for i in san.get_values_for_type(x509.IPAddress)}
            reste = c.not_valid_after_utc - maintenant
            refaire = not voulu <= deja or reste < dt.timedelta(days=30)
        except Exception:
            refaire = True

    if refaire:
        cle = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        san = [x509.DNSName(n) for n in noms] + [x509.IPAddress(ipaddress.ip_address(i)) for i in sorted(voulu)]
        cert = (x509.CertificateBuilder()
                .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, nom_local())]))
                .issuer_name(ca_cert.subject).public_key(cle.public_key())
                .serial_number(x509.random_serial_number())
                .not_valid_before(maintenant - dt.timedelta(days=1))
                .not_valid_after(maintenant + dt.timedelta(days=800))  # iOS: 825 days at most
                .add_extension(x509.SubjectAlternativeName(san), critical=False)
                .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
                .add_extension(x509.KeyUsage(digital_signature=True, key_encipherment=True,
                                             content_commitment=False, data_encipherment=False,
                                             key_agreement=False, key_cert_sign=False, crl_sign=False,
                                             encipher_only=False, decipher_only=False), critical=True)
                .add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False)
                .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(ca_cle.public_key()),
                               critical=False)
                .sign(ca_cle, hashes.SHA256()))
        srv_cle_f.write_bytes(cle.private_bytes(serialization.Encoding.PEM,
                                                serialization.PrivateFormat.TraditionalOpenSSL,
                                                serialization.NoEncryption()))
        srv_cert_f.write_bytes(cert.public_bytes(serialization.Encoding.PEM)
                               + ca_cert.public_bytes(serialization.Encoding.PEM))
    return srv_cert_f, srv_cle_f, ca_cert_f


# --------------------------------------------------------------------------- #
# Icon (PNG built without any dependency)
# --------------------------------------------------------------------------- #

def png_icone(taille: int = 180) -> bytes:
    """Simple icon: white wheel on a dark background."""
    c = taille / 2
    lignes = []
    for y in range(taille):
        ligne = bytearray([0])
        for x in range(taille):
            dx, dy = x - c + 0.5, y - c + 0.5
            r = (dx * dx + dy * dy) ** 0.5
            jante = 0.30 * taille < r < 0.40 * taille
            moyeu = r < 0.08 * taille
            rayon = (abs(dy) < 0.035 * taille and r < 0.32 * taille) or \
                    (abs(dx) < 0.035 * taille and dy > 0 and r < 0.32 * taille)
            if jante or moyeu or rayon:
                ligne += bytes((240, 240, 240))
            else:
                ligne += bytes((22, 27, 34))
        lignes.append(bytes(ligne))
    brut = zlib.compress(b"".join(lignes), 9)

    def bloc(t: bytes, d: bytes) -> bytes:
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n" + bloc(b"IHDR", struct.pack(">IIBBBBB", taille, taille, 8, 2, 0, 0, 0))
            + bloc(b"IDAT", brut) + bloc(b"IEND", b""))


# --------------------------------------------------------------------------- #
# Served files
# --------------------------------------------------------------------------- #

TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
         ".css": "text/css; charset=utf-8", ".json": "application/json; charset=utf-8",
         ".png": "image/png", ".svg": "image/svg+xml", ".mp4": "video/mp4"}


def reponse(statut: int, corps: bytes, type_: str, extra: list[tuple[str, str]] | None = None) -> Response:
    h = Headers([("Content-Type", type_), ("Content-Length", str(len(corps))),
                 ("Cache-Control", "no-store"), ("Connection", "close")] + (extra or []))
    raisons = {200: "OK", 302: "Found", 404: "Not Found"}
    return Response(statut, raisons.get(statut, "OK"), h, corps)


def fichier_page(chemin: str) -> Response:
    chemin = chemin.split("?", 1)[0]
    if chemin in ("", "/"):
        chemin = "/index.html"
    if chemin == "/icone.png":
        return reponse(200, ICONE, "image/png")
    if chemin == "/profils.json":
        profils = {}
        for f in sorted(PROFILS.glob("*.json")):
            try:
                profils[f.stem] = json.loads(f.read_text(encoding="utf-8"))
            except ValueError as e:
                print("  " + t("bad_profile", nom=f.name, err=e))
        return reponse(200, json.dumps(profils, ensure_ascii=False).encode(), TYPES[".json"])
    cible = (PAGE / chemin.lstrip("/")).resolve()
    if PAGE not in cible.parents or not cible.is_file():
        return reponse(404, b"not found", "text/plain; charset=utf-8")
    return reponse(200, cible.read_bytes(), TYPES.get(cible.suffix, "application/octet-stream"))


ICONE = png_icone()

# --------------------------------------------------------------------------- #
# Wheel: receiving the state
# --------------------------------------------------------------------------- #

DELAI_SECURITE = 0.35  # seconds without a message -> everything back to neutral


class Etat:
    def __init__(self, sortie: Sortie) -> None:
        self.sortie = sortie
        self.client = None
        self.dernier = 0.0
        self.compte = 0
        self.rtt = None
        self.valeurs = (0.0, 0.0, 0.0, 0)
        self.neutre_fait = True

    def neutre(self) -> None:
        self.valeurs = (0.0, 0.0, 0.0, 0)
        self.sortie.neutre()
        self.neutre_fait = True


async def gerer_ws(ws, etat: Etat) -> None:
    if ws.request.path.split("?")[0] != "/ws":
        await ws.close(1008, "chemin")
        return
    ancien = etat.client
    etat.client = ws
    adresse = ws.remote_address[0] if ws.remote_address else "?"
    if ancien is not None:  # the last to arrive takes control
        # Code 4000: the replaced page does not reconnect by itself (otherwise two
        # copies of the page, Safari tab and home screen icon, would steal control every second).
        asyncio.create_task(ancien.close(4000, "remplace"))  # do not wait
        journal(f"WS replaced: the old page is closed (code 4000), new = {adresse}")
    print("\n  " + t("phone_on", adr=adresse))
    journal(f"WS opened from {adresse} (agent: {ws.request.headers.get('User-Agent', '?')[:90]})")
    try:
        await ws.send(json.dumps({"t": "bonjour", "manette": etat.sortie.ok, "erreur": etat.sortie.erreur}))
        async for brut in ws:
            if ws is not etat.client:
                await ws.close(4000, "remplace")  # never 1000: the page would reconnect
                break
            try:
                m = json.loads(brut)
            except ValueError:
                continue
            genre = m.get("t")
            if genre == "e":  # state
                d, g, f, k = float(m.get("d", 0)), float(m.get("g", 0)), float(m.get("f", 0)), int(m.get("k", 0))
                if not all(map(math.isfinite, (d, g, f))):
                    continue
                etat.valeurs = (d, g, f, k)
                etat.sortie.appliquer(d, g, f, k)
                etat.dernier = time.monotonic()
                etat.compte += 1
                etat.neutre_fait = False
            elif genre == "p":  # round-trip measurement: send back as is
                await ws.send(json.dumps({"t": "p", "c": m.get("c")}))
            elif genre == "r":  # the phone reports its measured round trip
                etat.rtt = m.get("ms")
            elif genre == "diag":  # internal state of the page, for the log
                journal("DIAG " + json.dumps(m, ensure_ascii=False)[:600])
    except websockets.exceptions.ConnectionClosed:
        pass  # normal close or replacement: logged just below
    except Exception as e:  # noqa: BLE001
        journal(f"WS error ({adresse}): {type(e).__name__} {e}")
    finally:
        journal(f"WS closed ({adresse}) code={ws.close_code} reason={ws.close_reason!r}")
        if etat.client is ws:
            etat.client = None
            etat.neutre()
            print("\n  " + t("phone_off"))


async def veilleur(etat: Etat) -> None:
    """Safety: with no news from the phone, everything goes back to neutral. Also prints the state."""
    dernier_aff, dernier_compte = time.monotonic(), 0
    while True:
        await asyncio.sleep(0.05)
        now = time.monotonic()
        if not etat.neutre_fait and now - etat.dernier > DELAI_SECURITE:
            etat.neutre()
            print("\n  " + t("no_news"))
            journal(f"No news for {now - etat.dernier:.2f} s: everything back to neutral")
        if now - dernier_aff >= 1.0:
            hz = (etat.compte - dernier_compte) / (now - dernier_aff)
            dernier_aff, dernier_compte = now, etat.compte
            if etat.client is not None:
                d, g, f, k = etat.valeurs
                journal(f"RATE {hz:.0f} msg/s | round trip {etat.rtt} ms | d {d:+.2f} g {g:.2f} "
                        f"f {f:.2f} k {k:05x}")
            if etat.client is not None:
                d, g, f, k = etat.valeurs
                rtt = f"{etat.rtt:.0f} ms" if isinstance(etat.rtt, (int, float)) else "?"
                sys.stdout.write("\r  " + t("status", hz=hz, rtt=rtt, d=d, g=g, f=f, k=k) + "   ")
                sys.stdout.flush()


# --------------------------------------------------------------------------- #
# HTTP home page (certificate installation)
# --------------------------------------------------------------------------- #

STYLE_COMMUN = """body{font:17px -apple-system,system-ui,sans-serif;background:#0A0C0F;color:#ECEFF3;
padding:20px;line-height:1.45;margin:0 auto;max-width:900px}
a.b{display:block;background:linear-gradient(180deg,#ff7d33,#e85a0c);color:#fff;text-align:center;padding:16px;
border-radius:14px;text-decoration:none;font-weight:700;margin:14px 0}
ol li{margin:10px 0}code{color:#FF9A5C}b{color:#fff}h1,h2{letter-spacing:.02em}.doux{color:#7E8896}"""


def page_accueil(hote: str, port_https: int, lang: str = "en") -> bytes:
    """Page seen by the iPhone at http://<PC>:8080: certificate installation."""
    url = f"https://{hote}:{port_https}/"
    T = lambda cle, **kw: t(cle, lang, **kw)  # noqa: E731
    SENS = ' dir="rtl"' if lang == "ar" else ""  # simple text pages only
    return f"""<!DOCTYPE html><html lang="{lang}"{SENS}><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T("setup_title")}</title><style>{STYLE_COMMUN}</style></head><body>
<h2>{T("setup_h")}</h2>
<p>{T("setup_once")}</p>
<ol>
<li><a class="b" href="/autorite.cer">{T("setup_1")}</a>
{T("setup_1b")}</li>
<li>{T("setup_2")}</li>
<li>{T("setup_3", ca=html.escape(NOM_CA))}</li>
<li><a class="b" href="{url}">{T("setup_4")}</a></li>
<li>{T("setup_5")}</li>
</ol>
<p class="doux">{T("setup_addr")} : <code>{url}</code></p></body></html>""".encode()


def page_pc(hote: str, port_https: int, port_http: int, manette_ok: bool, erreur: str, lang: str = "en") -> bytes:
    """Page opened on the PC at start: two QR codes to scan with the phone camera."""
    try:
        dossier = str(Path(__file__).resolve().parent)
        if dossier not in sys.path:  # python -I removes the script folder
            sys.path.insert(0, dossier)
        from qr import svg as qr_svg  # same folder as this file
    except Exception:  # noqa: BLE001
        qr_svg = None
    T = lambda cle, **kw: t(cle, lang, **kw)  # noqa: E731
    SENS = ' dir="rtl"' if lang == "ar" else ""  # simple text pages only
    url_install = f"http://{hote}:{port_http}/"
    url_volant = f"https://{hote}:{port_https}/"
    def carte(titre: str, texte: str, url: str) -> str:
        image = qr_svg(url, module=7) if qr_svg else ""
        return (f'<div class="carte"><h2>{titre}</h2><div class="qr">{image}</div>'
                f'<p>{texte}</p><p class="doux">{T("or_type")} <code>{url}</code></p></div>')
    manette = (f'<p class="ok">● {T("pad_ok_html")}</p>' if manette_ok else
               f'<p class="ko">● {T("pad_ko_html", err=html.escape(erreur))}</p>')
    return f"""<!DOCTYPE html><html lang="{lang}"{SENS}><head><meta charset="utf-8">
<title>{T("pc_title")}</title><style>{STYLE_COMMUN}
.cartes{{display:flex;gap:20px;flex-wrap:wrap}}.carte{{flex:1 1 360px;background:#13171C;border-radius:18px;
padding:18px 22px;box-shadow:0 0 0 1px #ffffff12}}.carte h2{{margin:0 0 10px;color:#FF6B1A}}
.qr svg{{display:block;margin:6px auto;border-radius:10px;max-width:100%;height:auto}}
.ok{{color:#34D399}}.ko{{color:#FF4D4F}}</style></head><body>
<h1>{T("app")}</h1>
{manette}
<p>{T("pc_intro")}</p>
<div class="cartes">
{carte(T("card1_t"), T("card1_p"), url_install)}
{carte(T("card2_t"), T("card2_p"), url_volant)}
</div>
<p class="doux">{T("pc_foot")}</p>
</body></html>""".encode()


# --------------------------------------------------------------------------- #
# Start
# --------------------------------------------------------------------------- #

async def principal(port_https: int, port_http: int, navigateur: bool = True) -> None:
    nettoyer_journaux()
    cert, cle, ca = preparer_certificats()
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.load_cert_chain(cert, cle)

    sortie = Sortie()
    etat = Etat(sortie)
    ips = adresses_locales()
    hote = ips[0] if ips else nom_local()

    def adresse_de(connection) -> str:
        return connection.remote_address[0] if connection.remote_address else "?"

    def diag_http(connection, request) -> Response:
        """/diag?...: the page writes its state here when its WebSocket link is cut."""
        from urllib.parse import unquote_plus
        q = request.path.split("?", 1)[1] if "?" in request.path else ""
        q = unquote_plus(q).replace("\r", " ").replace("\n", " ")[:600]
        journal(f"DIAG-HTTP {adresse_de(connection)} {q}")
        return reponse(200, b"ok", "text/plain; charset=utf-8")

    async def requete_https(connection, request):
        p = request.path.split("?")[0]
        journal(f"HTTPS {adresse_de(connection)} {request.path[:120]}")
        if p == "/ws":
            return None  # WebSocket handshake
        if p == "/diag":
            return diag_http(connection, request)
        return fichier_page(request.path)

    def est_local(connection) -> bool:
        adr = connection.remote_address[0] if connection.remote_address else ""
        return adr in ("127.0.0.1", "::1")

    async def requete_http(connection, request):
        p = request.path.split("?")[0]
        journal(f"HTTP {adresse_de(connection)} {request.path[:120]}")
        if p == "/diag":
            return diag_http(connection, request)
        if p == "/autorite.cer":
            return reponse(200, ca.read_bytes(), "application/x-x509-ca-cert",
                           [("Content-Disposition", 'attachment; filename="phone_steering_wheel_ca.cer"')])
        lang = langue_requete(request.headers.get("Accept-Language"))
        # From this PC (or an Android phone plugged in with "adb reverse"), localhost is a secure
        # context: the wheel can be served without a certificate, at http://localhost:8080/volant/
        if est_local(connection):
            if p == "/pc":
                return reponse(200, page_pc(hote, port_https, port_http, sortie.ok, sortie.erreur, lang), TYPES[".html"])
            if p == "/ws":
                return None
            if p == "/volant" or p.startswith("/volant/"):
                return fichier_page(p[len("/volant"):] or "/")
            if p in ("/volant.js", "/icones.js", "/style.css", "/profils.json", "/icone.png", "/manifest.json", "/veille.mp4"):
                return fichier_page(p)
        return reponse(200, page_accueil(hote, port_https, lang), TYPES[".html"])

    async def http_ws(ws):
        if est_local(ws):
            await gerer_ws(ws, etat)
        else:
            await ws.close(1008, "utiliser https")

    print("=" * 64)
    print("  " + t("app").upper())
    print("=" * 64)
    if sortie.ok:
        print("  " + t("pad_ok"))
    else:
        print("  " + t("pad_ko"))
        print("    " + t("pad_fix", err=sortie.erreur))
    print()
    print(f"  {t('first_time')} : http://{hote}:{port_http}")
    print(f"  {t('wheel')} : https://{hote}:{port_https}")
    print(f"  ({t('or')} https://{nom_local()}:{port_https})")
    print("\n  " + t("page_opens"))
    print("  " + t("how_stop") + "\n")
    print(f"  {t('log_dir')} : {JOURNAUX}\n")
    journal(f"=== Server start (https {port_https}, http {port_http}, controller "
            f"{'OK' if sortie.ok else 'MISSING'}, addresses {ips})")

    async with serve(lambda ws: gerer_ws(ws, etat), "0.0.0.0", port_https, ssl=ctx,
                     process_request=requete_https, compression=None, ping_interval=None,
                     max_size=4096, close_timeout=1), \
               serve(http_ws, "0.0.0.0", port_http, process_request=requete_http,
                     compression=None, ping_interval=None, max_size=4096, close_timeout=1):
        if navigateur:  # the QR code page opens by itself on the PC
            try:
                webbrowser.open(f"http://127.0.0.1:{port_http}/pc")
            except Exception:  # noqa: BLE001
                pass
        await veilleur(etat)


def main() -> None:
    ap = argparse.ArgumentParser(description=t("ap_desc"))
    ap.add_argument("--port", type=int, default=8443, help=t("ap_port"))
    ap.add_argument("--http", type=int, default=8080, help=t("ap_http"))
    ap.add_argument("--sans-navigateur", "--no-browser", action="store_true", help=t("ap_nobrowser"))
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        asyncio.run(principal(a.port, a.http, not a.sans_navigateur))
    except KeyboardInterrupt:
        print("\n  " + t("stop"))


if __name__ == "__main__":
    main()
