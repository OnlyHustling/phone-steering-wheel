<p align="center"><img src="docs/images/hero_fr.png" alt="Volant téléphone : penche ton iPhone pour tourner" width="100%"></p>

<p align="center"><a href="README.md">English</a> · <b>Français</b> · <a href="README.es.md">Español</a> · <a href="README.it.md">Italiano</a> · <a href="README.pt.md">Português</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a></p>

# Volant téléphone (Phone Steering Wheel)

Tu tiens ton iPhone comme un volant et tu le penches pour tourner. Le gaz, le frein et les boutons sont sur l'écran.
Ton PC croit qu'une **manette Xbox 360** est branchée. Ça marche donc dans **BeamNG.drive**, **Euro Truck Simulator 2** et presque tous les jeux de voiture qui acceptent une manette.

- Gratuit pour un usage personnel.
- Aucune appli à installer sur le téléphone : tout passe par Safari.
- Tout reste chez toi, sur ton Wi-Fi. Rien ne part sur Internet.

<p align="center"><img src="docs/images/tilt_fr.gif" alt="On penche le téléphone, le volant tourne" width="70%"></p>

## Ce qu'il te faut

- Un **PC Windows 10 ou 11** : celui où tu joues.
- Un **iPhone**. Android devrait marcher aussi, mais nous ne l'avons pas encore testé.
- Le téléphone et le PC sur le **même Wi-Fi**.
- **10 minutes**, une seule fois, pour l'installation.

## Comment ça marche

<p align="center"><img src="docs/images/how_it_works_fr.png" alt="iPhone, Wi-Fi, PC, manette Xbox 360 virtuelle, jeu" width="100%"></p>

## 1. Installer sur le PC (une seule fois)

1. **Télécharge.** En haut de cette page, clique sur le bouton vert **`<> Code`**, puis sur **Download ZIP**.
2. **Décompresse.** Va dans tes Téléchargements. Fais un clic droit sur **phone-steering-wheel-main.zip**, puis **Extraire tout...** et **Extraire**. Un dossier s'ouvre.
3. **Installe.** Dans ce dossier, double-clique sur **`1_INSTALL.bat`**.
   - Si Windows affiche un écran bleu « Windows a protégé votre PC » (ou « votre ordinateur ») : clique sur **Informations complémentaires**, puis sur **Exécuter quand même**. C'est normal pour un fichier téléchargé.
   - Une fenêtre noire s'ouvre et fait presque tout toute seule. Elle installe Python si tu ne l'as pas, puis les morceaux du volant. Attends, ça peut prendre quelques minutes.
   - Une fenêtre **ViGEmBus Setup** s'ouvre : c'est la manette virtuelle. Clique sur **Next**, coche **I accept**, puis **Install**, puis **Finish**.
   - Windows demande « Voulez-vous autoriser... ? » (parfois 2 fois) : réponds **Oui** à chaque fois. Une fois pour la manette virtuelle, une fois pour le pare-feu, pour que ton téléphone puisse joindre le PC.
   - À la fin, la fenêtre affiche **C'EST INSTALLÉ !** et demande si tu veux lancer le volant. Appuie sur **O** pour le lancer tout de suite, ou **N** pour plus tard.
4. Un raccourci **Phone Steering Wheel** est apparu sur ton bureau. C'est lui que tu lanceras chaque fois.

## 2. Préparer l'iPhone (une seule fois)

Lance le volant : double-clic sur **Phone Steering Wheel** sur le bureau. Une fenêtre noire s'ouvre : laisse-la ouverte. Ensuite ton navigateur affiche une page avec deux QR codes.

<p align="center"><img src="docs/images/pc_page_fr.png" alt="La page du PC avec deux QR codes" width="80%"></p>

Ouvre l'**appareil photo** de l'iPhone et vise le code **1. La première fois**. Touche le lien jaune qui apparaît, puis suis ces trois étapes :

<p align="center"><img src="docs/images/certificate_fr.png" alt="Les trois étapes du certificat sur l'iPhone" width="100%"></p>

1. Touche **Autoriser** quand Safari demande de télécharger un profil.
2. Ouvre **Réglages**. Tout en haut, touche **Profil téléchargé**, puis **Installer** chaque fois qu'on te le demande. L'iPhone peut demander ton code.
3. Va dans **Réglages > Général > Informations > Réglages des certificats** (tout en bas). Allume **Phone Steering Wheel - local CA**, puis touche **Continuer**.

Pourquoi ? L'iPhone ne donne le capteur d'inclinaison qu'aux pages sécurisées. Ce certificat est fabriqué sur **ton** PC, pour **ton** volant. Il ne sert à rien d'autre.

**Astuce (après ta première partie) :** quand le volant est ouvert dans Safari, touche **Partager**, puis **Sur l'écran d'accueil**. Tu auras une icône **Volant** qui s'ouvre en plein écran, comme une vraie appli.

## 3. Jouer (chaque fois)

1. Sur le PC : double-clic sur **Phone Steering Wheel** (bureau). **Laisse la fenêtre noire ouverte** pendant que tu joues.
2. Sur l'iPhone : la première fois, scanne le code **2. Pour jouer**. Ensuite tu peux utiliser l'icône **Volant**.
3. Bloque la rotation de l'écran : fais glisser ton doigt depuis le coin en haut à droite de l'iPhone (ou depuis le bas si ton iPhone a un bouton rond), puis touche le **cadenas avec une flèche** pour qu'il devienne rouge.
4. Tiens le téléphone **couché sur le côté**, comme un vrai volant, et touche **Démarrer**. Si l'iPhone demande l'accès aux mouvements, touche **Autoriser**.
5. Tiens le téléphone droit devant toi. **Pose 2 doigts sur le volant dessiné** pour le remettre droit.
6. Lance ton jeu. La toute première fois, règle-le d'abord (voir « Régler le jeu » plus bas).

### Les commandes

<p align="center"><img src="docs/images/controls_fr.png" alt="Les commandes de l'écran" width="100%"></p>

Tu peux appuyer sur le gaz et le frein en même temps.

Chaque jeu a ses propres boutons. Change de jeu avec le bouton des réglages (en haut à droite). Au-dessus, l'écran de BeamNG.drive ; voici celui d'Euro Truck Simulator 2 :

<p align="center"><img src="docs/images/ets2_fr.png" alt="L'écran pour Euro Truck Simulator 2" width="80%"></p>

## Régler le jeu (une seule fois par jeu)

> Cette partie est un peu plus technique. Demande de l'aide si tu bloques.

Le jeu voit une manette Xbox 360 :

- **Direction** : stick gauche, axe horizontal.
- **Gaz** : gâchette droite (RT). **Frein** : gâchette gauche (LT).
- **Boutons** : chaque bouton de l'écran est un bouton de la manette. Dans le menu des contrôles du jeu, clique sur une action, puis appuie sur le bouton du téléphone.

**BeamNG.drive** : Options > Controls. La manette est reconnue toute seule. Dans *Filters*, choisis pour la manette un filtrage direct, sans lissage manette, sinon BeamNG ralentit la direction. Zone morte : 0.

**Euro Truck Simulator 2** : Options > Contrôles. Associe direction, accélérateur et frein à la manette. Mets la **non-linéarité entre 0 et 10 %** et la zone morte à 0. Associe ensuite les boutons : rapports, frein de parc, clignotants, warning, feux, klaxon, moteur, ralentisseur, essuie-glaces.

## Les réglages (bouton en haut à droite)

| Réglage | Ce que ça change |
|---|---|
| Jeu | BeamNG ou ETS2 : change les boutons et les valeurs de départ |
| Inclinaison pour braquer à fond | Plus petit = la direction réagit plus vite |
| Zone morte au centre | Petite zone au centre où rien ne bouge |
| Courbe | 1 = linéaire. Plus haut = plus doux au centre, plus précis sur l'autoroute |
| Lissage | Plus haut = plus doux, mais un peu plus lent |
| Inverser la direction | Si ça tourne à l'envers |
| Retourner l'écran | Si l'image est à l'envers |
| Recentrer | Comme les 2 doigts sur le volant |
| Valeurs du jeu | Remet les valeurs de départ du jeu choisi |

## Si ça ne marche pas

| Ce que tu vois | Ce qu'il faut faire |
|---|---|
| Point rouge, « déconnecté » | Vérifie que la fenêtre noire est ouverte sur le PC et que le téléphone est sur le **même Wi-Fi** |
| Toujours rouge | Le pare-feu bloque. Relance **`1_INSTALL.bat`** et réponds **Oui** quand Windows demande |
| Safari : « Cette connexion n'est pas privée » | Le certificat n'est pas installé ou pas allumé : refais « Préparer l'iPhone » |
| « Aucune mesure des capteurs » | Ferme Safari complètement (balaie l'appli vers le haut), rouvre-le et touche **Autoriser** |
| « Redresse un peu le téléphone » | Le téléphone est trop à plat : incline-le un peu vers toi |
| La voiture tire d'un côté | Pose 2 doigts sur le volant dessiné pour le recentrer |
| Ça saccade | Rapproche-toi de la box, ou mets le PC en Wi-Fi 5 GHz |
| La fenêtre noire s'arrête avec une erreur (« 10048 », « address already in use ») | Le volant est déjà ouvert dans une autre fenêtre noire : ferme-les toutes, puis relance |
| « Manette virtuelle absente » sur la page du PC, ou « pilote ViGEmBus manquant » sur le téléphone | Relance **`1_INSTALL.bat`** et clique bien sur **Install** dans ViGEmBus Setup |
| Tu as déplacé le dossier du volant | Relance **`1_INSTALL.bat`** depuis son nouvel endroit |
| L'icône Volant ne marche plus | L'adresse du PC a changé (box redémarrée). Rescanne le code **2. Pour jouer** et refais l'icône |

**Sécurité :** si le téléphone se déconnecte plus d'un tiers de seconde, le PC lâche les pédales et remet la direction droite.

**Réseau :** n'importe quel appareil de ton Wi-Fi peut ouvrir la page du volant tant que la fenêtre noire est ouverte. Utilise-le chez toi, pas sur un Wi-Fi public, et ferme la fenêtre noire quand tu as fini.

## Désinstaller

1. Supprime le dossier du volant et le raccourci du bureau.
2. Windows > Paramètres > Applications : désinstalle **ViGEmBus**.
3. iPhone > Réglages > Général > VPN et gestion de l'appareil : supprime le profil **Phone Steering Wheel**.
4. Pare-feu (facultatif) : tape `pare-feu` dans le menu Démarrer > Paramètres avancés > Règles de trafic entrant > supprime **Phone Steering Wheel**.

## Pour les curieux

- `serveur/volant.py` : le serveur du PC (Python, websockets, vgamepad). Il sert la page du volant en HTTPS sur le port 8443, plus une page d'installation en HTTP sur le port 8080.
- `page/` : la page du téléphone (HTML, CSS, JavaScript, sans bibliothèque). Elle parle 10 langues et prend celle du téléphone (l'anglais si la langue du téléphone n'en fait pas partie).
- `profils/*.json` : les boutons de chaque jeu. **Pour ajouter un jeu**, copie `beamng.json`, change le nom et les boutons, puis relance le volant.
- `serveur/qr.py` : un petit générateur de QR codes, sans dépendance.

Les idées et les problèmes se signalent dans l'onglet **Issues**. Si le projet te plaît, une étoile aide beaucoup.

## Licence

**Gratuit pour un usage personnel et tout autre usage non commercial**, sous la [licence PolyForm Noncommercial 1.0.0](LICENSE). Tu peux l'utiliser, le modifier et le partager, tant que ce n'est pas pour gagner de l'argent.

**Un usage commercial demande une licence payante.** Par exemple : le vendre, le mettre dans un produit payant ou s'en servir dans une entreprise. Ouvre une issue intitulée **Commercial license** et nous te répondrons.

Le code est « source-available » : ce n'est pas de l'open source au sens de l'OSI. Les icônes et les bibliothèques gardent leurs propres licences : voir [CREDITS.md](CREDITS.md).
