# -*- coding: utf-8 -*-
# Bloques «En YouTube» y «Capturas» del README de Cabra Beats (7 idiomas).
CH = "https://www.youtube.com/@IslandCrewYT"
FEAT = "-YFbvg1pZOY"   # Gente de Fuerteventura (subida automática programada)
SONGS = [("nVbYxRxvBDk", "Volver a El Hierro"), ("VYybiQ7dBYI", "Luna y marea"), ("K3L9EkbxjmA", "Sabor de El Hierro"),
         ("j4GIBbGFNE0", "Soy del Barrio"), ("d7fDfoFC7-s", "Ole en Casa Cecilia"), ("JVkEtxGS6M4", "Mantra Om Mani Padme Hum"),
         ("L1osOHr54aQ", "El Mar Susurra Un Secreto"), ("bHhmxOLyrcU", "Volver a la orilla"), ("lfD-4IXTlXQ", "El Hielo Negro del Malecón")]
PL = [("PLVWvqRA5gygY", "ISLAND CREW SONGS"), ("PLc7qHDXmEj7U", "Island Beats"), ("PLJkBMDd8rJUg", "FUERTEVENTURA"), ("PLbOmwOesG3l8", "EL HIERRO"),
      ("PLAMHZj7bUd98", "CANCIONES PARA RESTAURANTES"), ("PLH8B_hu0LwM8", "Jingles"), ("PLYIAYvSUijf0", "RELAX INSTRUMENTALES"),
      ("PLA1Hb0GV8i2s", "MANTRAS MAGICOS"), ("PLWA5uvBukVtc", "AUDIOLIBROS")]
SHOTS = ["estudio", "musica", "voz", "biblioteca", "videoclip", "portada"]

T = {
 "es": dict(tag="El software para crear tu artista interno: canciones, portadas, letras y videoclips con IA, y los sube a YouTube él solo.",
   h1="📺 En YouTube: lo que Cabra Beats publica solo", h2="📸 Capturas de la app",
   yt="Todo lo de este canal lo ha creado Cabra Beats: letra, música, voz, portada y videoclip. Programas la fecha y la app **sube cada canción a YouTube por sí sola**, con su portada como miniatura, la letra completa en la descripción, número de pieza y licencia, y la ordena en su lista de reproducción. Hoy el canal tiene **87 vídeos públicos en 9 listas**.",
   feat="Última subida automática: «Gente de Fuerteventura»", ch="Ver el canal @IslandCrewYT", lists="Listas de reproducción",
   shots=["Estudio de canciones: un botón rellena todo al azar con IA", "Música: escala, tempo, energía, ánimo e instrumentos", "Voz: tipo, acento, voz clonada propia o voz de Gemini",
          "Biblioteca: escuchar, programar la subida a YouTube y liberar espacio", "Videoclip de cine: cada canción con su propio universo visual", "Portada y artista: portada única lista para todas las plataformas"]),
 "en": dict(tag="The software to create your inner artist: AI songs, cover art, lyrics and music videos, uploaded to YouTube on its own.",
   h1="📺 On YouTube: what Cabra Beats publishes by itself", h2="📸 App screenshots",
   yt="Everything on this channel was created by Cabra Beats: lyrics, music, voice, cover art and music video. You pick a date and the app **uploads each song to YouTube by itself**, with its cover as the thumbnail, the full lyrics in the description, a piece and licence number, and files it in its playlist. The channel now has **87 public videos in 9 playlists**.",
   feat="Latest automatic upload: “Gente de Fuerteventura”", ch="Open the @IslandCrewYT channel", lists="Playlists",
   shots=["Song studio: one button fills everything at random with AI", "Music: key, tempo, energy, mood and instruments", "Voice: type, accent, your own cloned voice or a Gemini voice",
          "Library: listen, schedule the YouTube upload and free up space", "Cinematic music video: each song gets its own visual universe", "Cover and artist: a unique cover ready for every platform"]),
 "de": dict(tag="Die Software für deinen inneren Künstler: KI-Songs, Cover, Texte und Musikvideos – und sie lädt sie selbst auf YouTube hoch.",
   h1="📺 Auf YouTube: was Cabra Beats selbst veröffentlicht", h2="📸 Screenshots der App",
   yt="Alles auf diesem Kanal hat Cabra Beats erstellt: Text, Musik, Stimme, Cover und Musikvideo. Du wählst ein Datum und die App **lädt jeden Song selbstständig auf YouTube hoch**, mit dem Cover als Vorschaubild, dem kompletten Text in der Beschreibung, Stück- und Lizenznummer, und ordnet ihn in seine Playlist ein. Der Kanal hat heute **87 öffentliche Videos in 9 Playlists**.",
   feat="Letzter automatischer Upload: „Gente de Fuerteventura“", ch="Kanal @IslandCrewYT öffnen", lists="Playlists",
   shots=["Song-Studio: ein Knopf füllt alles zufällig mit KI aus", "Musik: Tonart, Tempo, Energie, Stimmung und Instrumente", "Stimme: Typ, Akzent, eigene geklonte Stimme oder Gemini-Stimme",
          "Bibliothek: anhören, YouTube-Upload planen und Speicher freigeben", "Kino-Musikvideo: jeder Song mit eigenem visuellen Universum", "Cover und Künstler: einzigartiges Cover für alle Plattformen"]),
 "pt": dict(tag="O software para criar o teu artista interior: canções, capas, letras e videoclipes com IA, e envia-os sozinho para o YouTube.",
   h1="📺 No YouTube: o que o Cabra Beats publica sozinho", h2="📸 Capturas da app",
   yt="Tudo neste canal foi criado pelo Cabra Beats: letra, música, voz, capa e videoclipe. Escolhes a data e a app **envia cada canção para o YouTube sozinha**, com a capa como miniatura, a letra completa na descrição, número de peça e licença, e arruma-a na sua playlist. O canal tem hoje **87 vídeos públicos em 9 playlists**.",
   feat="Último envio automático: «Gente de Fuerteventura»", ch="Abrir o canal @IslandCrewYT", lists="Playlists",
   shots=["Estúdio de canções: um botão preenche tudo ao acaso com IA", "Música: tom, tempo, energia, ambiente e instrumentos", "Voz: tipo, sotaque, a tua voz clonada ou voz do Gemini",
          "Biblioteca: ouvir, agendar o envio para o YouTube e libertar espaço", "Videoclipe de cinema: cada canção com o seu próprio universo visual", "Capa e artista: capa única pronta para todas as plataformas"]),
 "zh": dict(tag="打造你内心艺术家的软件：用 AI 创作歌曲、封面、歌词和音乐视频，并自动上传到 YouTube。",
   h1="📺 YouTube 上：Cabra Beats 自动发布的作品", h2="📸 应用截图",
   yt="这个频道上的一切都由 Cabra Beats 创作：歌词、音乐、人声、封面和音乐视频。你只需选好日期，应用就会**自动把每首歌上传到 YouTube**，用封面作缩略图，在描述中附上完整歌词、作品编号和授权编号，并归入对应的播放列表。目前频道共有 **9 个播放列表中的 87 个公开视频**。",
   feat="最新一次自动上传：《Gente de Fuerteventura》", ch="打开 @IslandCrewYT 频道", lists="播放列表",
   shots=["歌曲工作室：一个按钮用 AI 随机填好所有内容", "音乐：调式、速度、能量、情绪和乐器", "人声：类型、口音、你自己的克隆声音或 Gemini 声音",
          "曲库：试听、预约上传 YouTube 并释放空间", "电影感音乐视频：每首歌都有自己的视觉世界", "封面与艺术家：适用于所有平台的独特封面"]),
 "pl": dict(tag="Oprogramowanie do tworzenia twojego wewnętrznego artysty: piosenki, okładki, teksty i teledyski z AI, które samo wrzuca na YouTube.",
   h1="📺 Na YouTube: co Cabra Beats publikuje samo", h2="📸 Zrzuty ekranu aplikacji",
   yt="Wszystko na tym kanale stworzyło Cabra Beats: tekst, muzykę, głos, okładkę i teledysk. Wybierasz datę, a aplikacja **sama wrzuca każdą piosenkę na YouTube**, z okładką jako miniaturą, pełnym tekstem w opisie, numerem utworu i licencji, i dodaje ją do właściwej playlisty. Kanał ma dziś **87 publicznych filmów w 9 playlistach**.",
   feat="Ostatnia automatyczna publikacja: „Gente de Fuerteventura”", ch="Otwórz kanał @IslandCrewYT", lists="Playlisty",
   shots=["Studio piosenek: jeden przycisk wypełnia wszystko losowo z AI", "Muzyka: tonacja, tempo, energia, nastrój i instrumenty", "Głos: rodzaj, akcent, twój sklonowany głos lub głos Gemini",
          "Biblioteka: słuchanie, planowanie publikacji na YouTube i zwalnianie miejsca", "Kinowy teledysk: każda piosenka ma własny świat wizualny", "Okładka i artysta: unikalna okładka gotowa na każdą platformę"]),
 "ru": dict(tag="Программа, чтобы создать своего внутреннего артиста: песни, обложки, тексты и клипы с ИИ — и она сама загружает их на YouTube.",
   h1="📺 На YouTube: что Cabra Beats публикует сама", h2="📸 Скриншоты приложения",
   yt="Всё на этом канале создано Cabra Beats: текст, музыка, голос, обложка и клип. Ты выбираешь дату, а приложение **само загружает каждую песню на YouTube** — с обложкой в качестве превью, полным текстом в описании, номером произведения и лицензии — и добавляет её в нужный плейлист. Сейчас на канале **87 публичных видео в 9 плейлистах**.",
   feat="Последняя автоматическая загрузка: «Gente de Fuerteventura»", ch="Открыть канал @IslandCrewYT", lists="Плейлисты",
   shots=["Студия песен: одна кнопка заполняет всё случайным образом с ИИ", "Музыка: тональность, темп, энергия, настроение и инструменты", "Голос: тип, акцент, свой клонированный голос или голос Gemini",
          "Библиотека: слушать, планировать загрузку на YouTube и освобождать место", "Кино-клип: у каждой песни своя визуальная вселенная", "Обложка и артист: уникальная обложка для всех платформ"]),
}


def yt_block(k):
    t = T[k]
    th = lambda v: f"https://i.ytimg.com/vi/{v}/hqdefault.jpg"
    o = [f'\n<a id="a-yt"></a>\n\n## {t["h1"]}\n\n{t["yt"]}\n\n<div align="center">\n\n',
         f'<a href="https://www.youtube.com/watch?v={FEAT}"><img src="{th(FEAT)}" alt="Gente de Fuerteventura" width="80%"></a><br>\n<sub><b>▶ {t["feat"]}</b></sub>\n\n',
         f'<a href="{CH}"><img src="https://img.shields.io/badge/YouTube-%40IslandCrewYT-FF0000?style=for-the-badge&labelColor=07132D&logo=youtube&logoColor=white" alt="{t["ch"]}"></a>\n\n</div>\n\n<table>\n']
    for r in range(0, len(SONGS), 3):
        o.append("<tr>" + "".join(f'<td width="33%" align="center"><a href="https://www.youtube.com/watch?v={v}"><img src="{th(v)}" alt="{n}" width="100%"></a><br><sub><b>▶ {n}</b></sub></td>' for v, n in SONGS[r:r + 3]) + "</tr>\n")
    o.append(f'</table>\n\n**{t["lists"]}:** ' + " · ".join(f'[{n}](https://www.youtube.com/playlist?list={p})' for p, n in PL) + "\n")
    return "".join(o)


def shots_block(k):
    t = T[k]; c = [f'<td width="50%"><img src="assets/screens/{s}.jpg" alt="{cap}" width="100%"><br><sub><b>{cap}</b></sub></td>' for s, cap in zip(SHOTS, t["shots"])]
    return f'\n<a id="a-capturas"></a>\n\n## {t["h2"]}\n\n<table>\n' + "".join("<tr>" + "".join(c[i:i + 2]) + "</tr>\n" for i in range(0, len(c), 2)) + "</table>\n"


# ---------------- Banner de venta (frases que van pasando) ----------------
PITCH = {
 "es": (["¿Quieres crear tus propias canciones sin gastar una fortuna?", "¿Quieres crear un canal de YouTube y no sabes cómo?", "Hazlo con Cabra Beats."], ["CANCIONES", "PORTADAS", "VIDEOCLIPS", "YOUTUBE"]),
 "en": (["Want to make your own songs without spending a fortune?", "Want to start a YouTube channel but don't know how?", "Do it with Cabra Beats."], ["SONGS", "COVERS", "MUSIC VIDEOS", "YOUTUBE"]),
 "de": (["Eigene Songs machen, ohne ein Vermögen auszugeben?", "Einen YouTube-Kanal starten, aber du weißt nicht wie?", "Mach es mit Cabra Beats."], ["SONGS", "COVER", "MUSIKVIDEOS", "YOUTUBE"]),
 "pt": (["Queres criar as tuas próprias canções sem gastar uma fortuna?", "Queres criar um canal de YouTube e não sabes como?", "Fá-lo com o Cabra Beats."], ["CANÇÕES", "CAPAS", "VIDEOCLIPES", "YOUTUBE"]),
 "zh": (["想创作自己的歌曲，又不想花一大笔钱？", "想开一个 YouTube 频道，却不知道怎么做？", "用 Cabra Beats 来实现。"], ["歌曲", "封面", "音乐视频", "YOUTUBE"]),
 "pl": (["Chcesz tworzyć własne piosenki bez wydawania fortuny?", "Chcesz założyć kanał na YouTube i nie wiesz jak?", "Zrób to z Cabra Beats."], ["PIOSENKI", "OKŁADKI", "TELEDYSKI", "YOUTUBE"]),
 "ru": (["Хочешь создавать свои песни, не тратя целое состояние?", "Хочешь запустить канал на YouTube, но не знаешь как?", "Сделай это с Cabra Beats."], ["ПЕСНИ", "ОБЛОЖКИ", "КЛИПЫ", "YOUTUBE"]),
}
PITCH_IMGS = ["assets/cabra-hero.jpg", "assets/screens/estudio.jpg", "assets/screens/biblioteca.jpg", "assets/screens/videoclip.jpg", "assets/screens/portada.jpg", "assets/cabra-suite.jpg"]


def _wrap(t, cjk):
    lim = 11 if cjk else 22
    if cjk: return [t[i:i + lim] for i in range(0, len(t), lim)]
    out, cur = [], ""
    for w in t.split(" "):
        if cur and len(cur) + 1 + len(w) > lim: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur]


def hero_pitch(K):
    import re, html
    for l, (ph, chips) in PITCH.items():
        fn = f"hero-{l}.svg"
        K.hero_banner(fn, PITCH_IMGS, ["CABRA BEATS"], " ", chips, kicker="CABRA BEATS · ISLAND CREW", eq=True)
        p = f"{K.OUT}/{fn}"; s = open(p, encoding="utf-8").read()
        s = re.sub(r'<text x="56" y="170" [^>]*font-weight="900".*?</text>', "", s, flags=re.S)      # título grande y glitches
        s = re.sub(r'<g clip-path="url\(#typing\)">.*?</g>\n<rect x="56" y="\d+" width="10" height="20".*?</rect>', "", s, flags=re.S)
        s = s.replace('y="268"', 'y="392"').replace('cy="283"', 'cy="407"').replace('y="288"', 'y="412"')   # chips abajo
        cjk = l == "zh"; n = len(ph); slot = 4.5; dur = n * slot; g = ""
        for i, t in enumerate(ph):
            lines = [x.replace("\u00a0", " ") for x in _wrap(t.replace("Cabra Beats", "Cabra\u00a0Beats"), cjk)]; last = i == n - 1
            fs = (40 if not cjk else 44) if last else (34 if cjk else min(38, int(540 / (max(len(x) for x in lines) * 0.62))))
            y0 = 175 if len(lines) <= 2 else 150
            A, B = i * slot / dur, (i + 1) * slot / dur; f = 0.4 / dur
            if i == 0: kt, vals = [0, f, B - f, B, 1], [0, 1, 1, 0, 0]
            elif B >= 1: kt, vals = [0, A - 0.0001, A + f, 1 - f, 1], [0, 0, 1, 1, 0]
            else: kt, vals = [0, A - 0.0001, A + f, B - f, B, 1], [0, 0, 1, 1, 0, 0]
            fill = "url(#g)" if last else K.INK
            tx = "".join(f'<text x="56" y="{y0 + j * (fs + 14)}" {K._TF} font-size="{fs}" font-weight="900" fill="{fill}"{" filter=\"url(#glow)\"" if last else ""}>{html.escape(x)}</text>' for j, x in enumerate(lines))
            g += (f'<g opacity="0"><animate attributeName="opacity" values="{";".join(map(str, vals))}" keyTimes="{";".join(f"{k:.4f}" for k in kt)}" dur="{dur}s" repeatCount="indefinite"/>'
                  f'<animateTransform attributeName="transform" type="translate" values="0 14;0 0;0 0;0 -8" keyTimes="0;{(A+f):.4f};{(B-f):.4f};1" dur="{dur}s" repeatCount="indefinite"/>{tx}</g>')
        s = s.replace("</svg>", g + "</svg>")
        open(p, "w", encoding="utf-8").write(s)
