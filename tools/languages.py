"""All site text. English is the source; every key needs all languages, or build.py stops."""
ORDER = ["en", "fr", "es", "pt", "de", "ja"]
NAMES = {"en": "English", "fr": "Français", "es": "Español", "pt": "Português", "de": "Deutsch", "ja": "日本語"}
HTML_LANG = {"en": "en", "fr": "fr-CA", "es": "es", "pt": "pt-BR", "de": "de", "ja": "ja"}
HOME = {"en": "/", "fr": "/fr/", "es": "/es/", "pt": "/pt/", "de": "/de/", "ja": "/ja/"}
PRIVACY = {"en": "/privacy/", "fr": "/fr/confidentialite/", "es": "/es/privacidad/", "pt": "/pt/privacidade/", "de": "/de/datenschutz/", "ja": "/ja/privacy/"}
LANGUAGE_WORD = {"en": "Language", "fr": "Langue", "es": "Idioma", "pt": "Idioma", "de": "Sprache", "ja": "言語"}

# (before, English, after), then fr, es, pt, de, ja. "before" and "after" pin down where the text sits in the page.
PAGE = [
 (("", "Emotifs: ambient worlds for sleep, focus and quiet", ""), "Emotifs : des mondes d’ambiance pour dormir, se concentrer et souffler", "Emotifs: mundos ambientales para dormir, concentrarse y desconectar", "Emotifs: mundos ambientes para dormir, focar e desacelerar", "Emotifs: Ambient-Welten zum Schlafen, Fokussieren und Abschalten", "Emotifs：眠り、集中、静けさのためのアンビエントな世界"),
 (('name="description" content="', "Emotifs makes long, slow ambient videos with original music. Fall asleep under an aurora, work beside flowers in glitch art, read on a night train, or drift by a sea on another world.", '"'), "Emotifs crée de longues vidéos d’ambiance sur une musique originale. Endormez-vous sous une aurore, travaillez près de fleurs en glitch art, lisez à bord d’un train de nuit ou rêvez devant la mer d’un autre monde.", "Emotifs crea largos videos ambientales con música original. Duérmete bajo una aurora, trabaja junto a flores en glitch art, lee en un tren nocturno o sueña frente al mar de otro mundo.", "Emotifs cria longos vídeos ambientes com música original. Adormeça sob uma aurora, trabalhe ao lado de flores em glitch art, leia em um trem noturno ou sonhe diante do mar de outro mundo.", "Emotifs macht lange, langsame Ambient-Videos mit eigener Musik. Schlaf unter Nordlichtern ein, arbeite neben Glitch-Art-Blumen, lies im Nachtzug oder träum am Meer einer fremden Welt.", "Emotifsは、オリジナル音楽とともに流れる、長くゆったりとしたアンビエント映像を制作しています。オーロラの下で眠り、グリッチアートの花のそばで働き、夜の列車で本を読み、別の世界の海辺でまどろむ。"),
 (('og:description" content="', "Long, slow ambient videos with original music.", '"'), "De longues vidéos d’ambiance sur une musique originale.", "Largos videos ambientales con música original.", "Longos vídeos ambientes com música original.", "Lange, langsame Ambient-Videos mit eigener Musik.", "オリジナル音楽とともに流れる、長くゆったりとしたアンビエント映像。"),
 (('aria-label="', "Choose a world", '"'), "Choisir un monde", "Elegir un mundo", "Escolher um mundo", "Eine Welt wählen", "世界を選ぶ"),
 (('aria-label="', "Worlds", '"'), "Mondes", "Mundos", "Mundos", "Welten", "世界"),
 # Scenes: names stay in English
 (("", "A frozen lake at nightfall", ""), "Un lac gelé à la tombée de la nuit", "Un lago helado al caer la noche", "Um lago congelado ao anoitecer", "Ein zugefrorener See am Abend", "日が暮れてゆく、凍った湖"),
 (("", "8 hours, for deep sleep", ""), "8 heures, pour un sommeil profond", "8 horas, para dormir profundamente", "8 horas, para dormir profundamente", "8 Stunden, für tiefen Schlaf", "8時間、深い眠りのために"),
 (("", "Flowers in a failing memory", ""), "Des fleurs dans une mémoire défaillante", "Flores en una memoria que falla", "Flores em uma memória que falha", "Blumen in einem versagenden Speicher", "壊れかけた記憶の中の花"),
 (("", "3 hours, for focus at any hour", ""), "3 heures, pour se concentrer à toute heure", "3 horas, para concentrarse a cualquier hora", "3 horas, para focar a qualquer hora", "3 Stunden, für Konzentration zu jeder Zeit", "3時間、いつでも集中できるように"),
 (("", "Tokyo in the rain", ""), "Tokyo sous la pluie", "Tokio bajo la lluvia", "Tóquio na chuva", "Tokio im Regen", "雨の東京"),
 (("", "3 hours, to study and unwind", ""), "3 heures, pour étudier et décompresser", "3 horas, para estudiar y relajarse", "3 horas, para estudar e relaxar", "3 Stunden, zum Lernen und Entspannen", "3時間、勉強とリラックスのために"),
 (("", "A quiet tide on another world", ""), "Une marée tranquille sur un autre monde", "Una marea tranquila en otro mundo", "Uma maré tranquila em outro mundo", "Eine stille Flut auf einer anderen Welt", "別の世界の、静かな潮"),
 (("", "3 hours, for focus and drift", ""), "3 heures, pour se concentrer et rêver", "3 horas, para concentrarse y soñar", "3 horas, para focar e relaxar", "3 Stunden, zum Fokussieren und Träumen", "3時間、集中とまどろみのために"),
 # Controls
 (("", "Play with sound", ""), "Écouter avec le son", "Reproducir con sonido", "Ouvir com som", "Mit Ton abspielen", "音楽を流す"),
 (("", "Turn sound on", ""), "Activer le son", "Activar el sonido", "Ativar o som", "Ton einschalten", "音をオンにする"),
 (("", "Turn sound off", ""), "Couper le son", "Quitar el sonido", "Desativar o som", "Ton ausschalten", "音をオフにする"),
 (('"aria-label","', "Sound", '"'), "Son", "Sonido", "Som", "Ton", "音"),
 (('aria-label="', "Timer", '"'), "Minuterie", "Temporizador", "Timer", "Timer", "タイマー"),
 (("", "Set a timer", ""), "Régler une minuterie", "Programar un temporizador", "Programar um timer", "Timer stellen", "タイマーを設定"),
 (("", "Timer running", ""), "Minuterie en cours", "Temporizador en marcha", "Timer em andamento", "Timer läuft", "タイマー作動中"),
 (("", "Fade out after", ""), "Fondu au noir après", "Fundido a negro después de", "Escurecer a tela após", "Ausblenden nach", "終了するまでの時間"),
 ((">", "15 min", "<"), "15 min", "15 min", "15 min", "15 Min.", "15分"),
 ((">", "30 min", "<"), "30 min", "30 min", "30 min", "30 Min.", "30分"),
 ((">", "45 min", "<"), "45 min", "45 min", "45 min", "45 Min.", "45分"),
 ((">", "1 hour", "<"), "1 heure", "1 hora", "1 hora", "1 Std.", "1時間"),
 ((">", "2 hours", "<"), "2 heures", "2 horas", "2 horas", "2 Std.", "2時間"),
 ((">", "3 hours", "<"), "3 heures", "3 horas", "3 horas", "3 Std.", "3時間"),
 (("", "Turn timer off", ""), "Arrêter la minuterie", "Apagar el temporizador", "Desligar o timer", "Timer ausschalten", "タイマーをオフにする"),
 (("", "Moving picture", ""), "Image animée", "Imagen en movimiento", "Imagem em movimento", "Bewegtes Bild", "動く映像"),
 (("", "Pause picture", ""), "Mettre l’image en pause", "Pausar la imagen", "Pausar a imagem", "Bild anhalten", "映像を一時停止"),
 (("", "Play picture", ""), "Relancer l’image", "Reanudar la imagen", "Retomar a imagem", "Bild abspielen", "映像を再生"),
 (("", "Exit full screen", ""), "Quitter le plein écran", "Salir de pantalla completa", "Sair da tela cheia", "Vollbild beenden", "全画面表示を終了"),
 (("", "Full screen", ""), "Plein écran", "Pantalla completa", "Tela cheia", "Vollbild", "全画面表示"),
 (("", "Time’s up", ""), "C’est terminé", "Se acabó el tiempo", "O tempo acabou", "Die Zeit ist um", "時間になりました"),
 (("", "Click or tap to come back", ""), "Cliquez ou touchez pour revenir", "Haz clic o toca para volver", "Clique ou toque para voltar", "Klick oder tipp, um zurückzukehren", "クリックまたはタップで戻る"),
 # About
 (("", "Electronic motifs for every mood", ""), "Des motifs électroniques pour chaque humeur", "Motivos electrónicos para cada estado de ánimo", "Motivos eletrônicos para cada estado de espírito", "Elektronische Motive für jede Stimmung", "あらゆる気分に、電子のモチーフを"),
 (("", "Emotifs makes long, slow videos to leave on.", ""), "Emotifs crée de longues vidéos à laisser tourner.", "Emotifs crea videos largos y lentos para dejar puestos.", "Emotifs cria vídeos longos e lentos para deixar rodando.", "Emotifs macht lange, langsame Videos zum Laufenlassen.", "Emotifsは、流したままにしておける、長くゆったりとした映像を作っています。"),
 (("", " Put one on a screen while you sleep, work or read, and let it change so gradually you hardly notice.", ""), " Mettez-en une à l’écran pendant que vous dormez, travaillez ou lisez, et laissez-la évoluer si doucement que vous le remarquez à peine.", " Pon uno en una pantalla mientras duermes, trabajas o lees, y deja que cambie tan poco a poco que apenas lo notes.", " Coloque um na tela enquanto você dorme, trabalha ou lê, e deixe que ele mude tão aos poucos que você mal perceba.", " Lass eins auf einem Bildschirm laufen, während du schläfst, arbeitest oder liest. Es verändert sich so allmählich, dass du es kaum bemerkst.", "眠るとき、働くとき、本を読むときに、画面に映しておいてください。気づかないほどゆっくりと、景色が移り変わっていきます。"),
 (("", "Each world has its own picture and its own music, made for each other. No stock footage and no borrowed tracks.", ""), "Chaque monde a son image et sa musique, faites l’une pour l’autre. Aucune vidéo de banque d’images, aucune musique empruntée.", "Cada mundo tiene su propia imagen y su propia música, hechas la una para la otra. Sin videos de archivo ni música prestada.", "Cada mundo tem sua própria imagem e sua própria música, feitas uma para a outra. Sem vídeos de banco de imagens nem músicas emprestadas.", "Jede Welt hat ihr eigenes Bild und ihre eigene Musik, füreinander gemacht. Kein Stockmaterial und keine geliehenen Stücke.", "それぞれの世界に、互いのために作られた映像と音楽があります。素材映像も、借りものの曲も使っていません。"),
 (("", "The full-length videos are coming to YouTube.", ""), "Les vidéos complètes arrivent bientôt sur YouTube.", "Los videos completos llegarán pronto a YouTube.", "Os vídeos completos chegam em breve ao YouTube.", "Die Videos in voller Länge kommen bald auf YouTube.", "フルバージョンは、まもなくYouTubeで公開します。"),
]
PRIVACY_PAGE = [
 (("", "What emotifs.com does and does not collect.", ""), "Ce que emotifs.com recueille et ne recueille pas.", "Qué recopila y qué no recopila emotifs.com.", "O que o emotifs.com coleta e o que não coleta.", "Was emotifs.com erfasst und was nicht.", "emotifs.comが収集する情報と、収集しない情報について。"),
 (('aria-label="', "Emotifs home", '"'), "Accueil Emotifs", "Inicio de Emotifs", "Página inicial do Emotifs", "Emotifs-Startseite", "Emotifsのホーム"),
 (("", "This site has no cookies, analytics, ads or forms.", ""), "Ce site n’utilise ni témoins (cookies), ni outils d’analyse, ni publicité, ni formulaires.", "Este sitio no usa cookies, herramientas de análisis, anuncios ni formularios.", "Este site não usa cookies, ferramentas de análise, anúncios nem formulários.", "Diese Website verwendet keine Cookies, keine Analysetools, keine Werbung und keine Formulare.", "このサイトでは、Cookie、アクセス解析、広告、フォームを使用していません。"),
 (("", "Like most websites, it keeps basic visit logs, including IP addresses, for security.", ""), "Comme la plupart des sites, il conserve un journal de base des visites, y compris les adresses IP, pour des raisons de sécurité.", "Como la mayoría de los sitios web, guarda un registro básico de visitas, incluidas las direcciones IP, por motivos de seguridad.", "Como a maioria dos sites, ele mantém um registro básico de visitas, incluindo endereços IP, por motivos de segurança.", "Wie die meisten Websites führt sie aus Sicherheitsgründen einfache Zugriffsprotokolle, einschließlich IP-Adressen.", "多くのウェブサイトと同様に、セキュリティのため、IPアドレスを含む基本的なアクセスログを保存しています。"),
 (("", "Questions? ", "<a"), "Des questions? ", "¿Preguntas? ", "Dúvidas? ", "Fragen? ", "お問い合わせ："),
]
PRIVACY_WORD = {"en": "Privacy", "fr": "Confidentialité", "es": "Privacidad", "pt": "Privacidade", "de": "Datenschutz", "ja": "プライバシー"}
