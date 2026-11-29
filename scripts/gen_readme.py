# Genera README.md (ES) y README.en.md (EN) de Cabra Beats con el estilo visual de Island Crew. Uso: python3 scripts/gen_readme.py
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readme_kit as K

LI = "https://www.linkedin.com/in/maximiliano-olmos-sanchez/"
ME = f"[Maximiliano Olmos Sánchez]({LI})"
U = "assets/ui/"
DL = "https://github.com/maximiliano-olmos-developer/island-crew-downloads"
NAVK = ["que", "func", "flujo", "arq", "tec", "lic"]
ANCH = ["a-que", "a-func", "a-flujo", "a-arq", "a-tec", "a-lic"]
STACK = [("Python", "3", "3776AB", "python"), ("Swift", "native window", "F05138", "swift"), ("ACE-Step", "1.5 · music", "FFB52E", None),
         ("Ollama", "local lyrics", "00D9FF", "ollama"), ("Gemini", "TTS accents", "873DFF", "googlegemini"), ("RVC", "own voice", "FF6B47", None),
         ("FFmpeg", "video clips", "007808", "ffmpeg"), ("Pillow", "covers", "00D9FF", None), ("YouTube", "Data API v3", "FF0000", "youtube"), ("macOS", "Apple silicon", "000000", "apple")]

L = {
"es": dict(file="README.md", nav=["QUÉ ES", "FUNCIONES", "FLUJO", "ARQUITECTURA", "TECNOLOGÍA", "LICENCIA"],
 tag="Música original con IA para negocios y cualquier proyecto: canción, portada, videoclip y YouTube, todo en tu Mac.",
 sec=[("QUÉ ES", "un estudio musical con IA que vive en tu Mac"), ("QUÉ HACE", "seis máquinas, una sola canción"), ("FLUJO", "de una idea a la canción publicada"),
      ("ARQUITECTURA", "ventana nativa, servidor local y motores"), ("TECNOLOGÍA", "con qué está construido"), ("ESTILOS E IDIOMAS", "el sonido que eliges es el que suena"),
      ("INSTALAR Y USAR", "dónde descargarlo y cómo arrancarlo"), ("LICENCIA", "obra original · todos los derechos reservados")],
 stats=[("100%", "EN TU MAC"), ("0 €", "COSTE"), ("15+", "ESTILOS"), ("4", "IDIOMAS PRINCIPALES")],
 ticker=["CANCIONES Y JINGLES", "LETRAS ÚNICAS", "PORTADA ÚNICA POR CANCIÓN", "VIDEOCLIP CON LETRA SINCRONIZADA", "SUBIDA A YOUTUBE", "ES · EN · IT · DE", "HECHO EN CANARIAS"],
 pipe=(["IDEA", "LETRA", "MÚSICA", "PORTADA", "VIDEOCLIP", "YOUTUBE"], ["negocio · estilo", "Ollama · única", "ACE-Step", "arte único", "letra a tiempo", "con ficha"]),
 cards=[("text", "LETRAS CON IA", "Letras que riman y nunca se repiten, con jerga canaria si la pides."),
        ("reel", "MÚSICA REAL", "Canciones y jingles con ACE-Step en el estilo, voz y acento que eliges."),
        ("mic", "VOZ CON ACENTO", "Rap o recitado con voces de Gemini y acento real, ajustado a compases."),
        ("fx", "PORTADAS ÚNICAS", "Una portada distinta por canción, con la cabra y la marca Island Crew."),
        ("out", "VIDEOCLIP DE CINE", "Cada canción con su universo visual y la letra justo cuando suena."),
        ("up", "SUBIDA A YOUTUBE", "Con ficha, licencia y control de duplicados por huella digital.")],
 what="**Cabra Beats** es el software de creación musical de **Island Crew** para negocios (restaurantes, bares, cafeterías…) y todo tipo de proyectos. Es una app de escritorio para Mac, con ventana nativa en Swift y servidor Python local, que escribe la letra, crea la música, diseña la portada, monta el videoclip y lo sube a YouTube.",
 note="Funciona en tu Mac y gratis. La voz clonada (RVC) es **solo para tu propia voz o la de personas que te hayan dado permiso**.",
 arch="La ventana nativa (Swift) abre la interfaz servida por `cabra-beats-app.py` solo en `127.0.0.1` y con un token por sesión. El servidor coordina los motores locales y guarda la biblioteca en el disco de datos.",
 mer=("Ventana nativa<br>Swift", "cabra-beats-app.py<br>servidor local + token", "Letras<br>Ollama", "Música<br>ACE-Step :8001", "Voz<br>Gemini TTS · RVC", "Portada<br>Pillow", "Videoclip<br>FFmpeg", "Biblioteca<br>huellas · fichas", "YouTube<br>Data API"),
 styles="Catálogo base (se combinan entre sí):", langs="Idiomas principales: **español, inglés, italiano y alemán**; acentos de España, Canarias, Argentina y más.",
 inst=f"**Descarga gratuita** dentro de la Island Crew Suite para Mac: **[island-crew-downloads]({DL})**.",
 req="Requisitos: Mac con chip Apple, 16 GB de memoria y unos 30 GB libres en un disco APFS para los motores (se descargan de sus webs oficiales).",
 run="Desde el código: `bash scripts/app-nativa/construir.sh` construye el icono; `scripts/cabra-beats-lanzar.sh` lo abre y `scripts/cabra-beats-parar.sh` lo detiene.",
 sec_note="Los secretos de YouTube (`client_secret.json`, `token.json`) viven solo en `~/IslandCrewAI/youtube/` y **no** están en este repositorio. Las subidas salen como **privadas** y con contenido sintético declarado.",
 lic=f"Obra original de {ME} creada con Cabra Beats, software de Island Crew Marketing. **Todos los derechos reservados.** Para usar la música o el software, escribe a **hola@islandcrew.es**.",
 credit=f"Creado por **{ME}** para Island Crew Marketing", made="Hecho en Canarias 🌴",
 h=["🎧 Qué es", "⚡ Qué hace", "🔁 Flujo", "🏗️ Arquitectura", "🛠️ Tecnología", "🎚️ Estilos e idiomas", "🚀 Instalar y usar", "📜 Licencia"]),
"en": dict(file="README.en.md", nav=["WHAT IT IS", "FEATURES", "WORKFLOW", "ARCHITECTURE", "TECH STACK", "LICENSE"],
 tag="Original AI music for businesses and any project: song, cover, music video and YouTube, all on your Mac.",
 sec=[("WHAT IT IS", "an AI music studio living on your Mac"), ("WHAT IT DOES", "six machines, one song"), ("WORKFLOW", "from an idea to a published song"),
      ("ARCHITECTURE", "native window, local server and engines"), ("TECH STACK", "what it is built with"), ("STYLES & LANGUAGES", "the sound you pick is the sound you get"),
      ("INSTALL & RUN", "where to download it and how to start it"), ("LICENSE", "original work · all rights reserved")],
 stats=[("100%", "ON YOUR MAC"), ("€0", "COST"), ("15+", "STYLES"), ("4", "MAIN LANGUAGES")],
 ticker=["SONGS & JINGLES", "UNIQUE LYRICS", "ONE COVER PER SONG", "MUSIC VIDEO WITH SYNCED LYRICS", "YOUTUBE UPLOAD", "ES · EN · IT · DE", "MADE IN THE CANARY ISLANDS"],
 pipe=(["IDEA", "LYRICS", "MUSIC", "COVER", "MUSIC VIDEO", "YOUTUBE"], ["business · style", "Ollama · unique", "ACE-Step", "unique art", "lyrics on time", "with credits"]),
 cards=[("text", "AI LYRICS", "Rhyming lyrics that never repeat, with Canarian slang if you want it."),
        ("reel", "REAL MUSIC", "Songs and jingles with ACE-Step in the style, voice and accent you pick."),
        ("mic", "VOICE WITH ACCENT", "Rap or spoken word with Gemini voices and real accents, locked to the bars."),
        ("fx", "UNIQUE COVERS", "A different cover for every song, with the goat and the Island Crew brand."),
        ("out", "CINEMATIC VIDEO", "Each song gets its own visual universe and lyrics right on the beat."),
        ("up", "YOUTUBE UPLOAD", "With credits, licence and duplicate control by digital fingerprint.")],
 what="**Cabra Beats** is **Island Crew**'s music creation software for businesses (restaurants, bars, cafés…) and any kind of project. It is a Mac desktop app, with a native Swift window and a local Python server, that writes the lyrics, makes the music, designs the cover, builds the music video and uploads it to YouTube.",
 note="It runs on your Mac and costs nothing. Voice cloning (RVC) is **only for your own voice or people who gave you permission**.",
 arch="The native window (Swift) opens the interface served by `cabra-beats-app.py` on `127.0.0.1` only, with a per-session token. The server coordinates the local engines and keeps the library on the data disk.",
 mer=("Native window<br>Swift", "cabra-beats-app.py<br>local server + token", "Lyrics<br>Ollama", "Music<br>ACE-Step :8001", "Voice<br>Gemini TTS · RVC", "Cover<br>Pillow", "Music video<br>FFmpeg", "Library<br>fingerprints · credits", "YouTube<br>Data API"),
 styles="Base catalogue (styles can be blended):", langs="Main languages: **Spanish, English, Italian and German**; accents from Spain, the Canary Islands, Argentina and more.",
 inst=f"**Free download** inside the Island Crew Suite for Mac: **[island-crew-downloads]({DL})**.",
 req="Requirements: Apple silicon Mac, 16 GB of memory and about 30 GB free on an APFS disk for the engines (downloaded from their official sites).",
 run="From source: `bash scripts/app-nativa/construir.sh` builds the icon; `scripts/cabra-beats-lanzar.sh` opens it and `scripts/cabra-beats-parar.sh` stops it.",
 sec_note="YouTube secrets (`client_secret.json`, `token.json`) live only in `~/IslandCrewAI/youtube/` and are **not** in this repository. Uploads go out as **private** with synthetic content declared.",
 lic=f"Original work by {ME}, created with Cabra Beats, software by Island Crew Marketing. **All rights reserved.** To use the music or the software, write to **hola@islandcrew.es**.",
 credit=f"Created by **{ME}** for Island Crew Marketing", made="Made in the Canary Islands 🌴",
 h=["🎧 What it is", "⚡ What it does", "🔁 Workflow", "🏗️ Architecture", "🛠️ Tech stack", "🎚️ Styles & languages", "🚀 Install & run", "📜 License"]),
}

from readme_tr import TR
L.update(TR)


def svgs():
    K.OUT = "assets/ui"; K.pulse()
    for k, x in L.items():
        for n, lab, col in zip(NAVK, x["nav"], [K.SU, K.CY, K.VI, K.SU, K.CY, K.CO]):
            K.nav(f"{k}-{n}", lab, col)
        for i, (a, b) in enumerate(x["sec"]):
            K.section(f"section-{k}-{i+1}.svg", f"{i+1:02d}", a, b)
        K.stats(f"stats-{k}.svg", [(a, b, c) for (a, b), c in zip(x["stats"], [K.SU, K.CY, K.VI, K.CO])])
        K.ticker(f"ticker-{k}.svg", x["ticker"])
        K.pipeline(f"pipeline-{k}.svg", *x["pipe"])
        for i, (ic, ti, tx) in enumerate(x["cards"]):
            K.card(f"feature-{k}-{i+1}.svg", ic, ti, K.wrap(tx), [K.SU, K.CY, K.VI, K.CO, K.SU, K.CY][i])


import readme_yt as YT
def build(k):
    x = L[k]; o = []; a = o.append
    estilos = [e.get("nombre", e) if isinstance(e, dict) else e for e in json.load(open("scripts/estilos-web.json", encoding="utf-8"))]

    def H(i, anchor=None):
        if anchor: a(f'\n<a id="{anchor}"></a>\n')
        a(f'\n<img src="{U}section-{k}-{i}.svg" alt="{x["sec"][i-1][0]}" width="100%">\n\n## {x["h"][i-1]}\n\n')

    a('<div align="center">\n\n<p>🌐 ' + " ".join(f'<a href="{f}"><img src="https://img.shields.io/badge/{n}-{"FFB52E" if c == k else "161B22"}?style=flat-square&labelColor=07132D" alt="{n}"></a>' for c, n, f in [("es", "Espa%C3%B1ol", "README.md"), ("en", "English", "README.en.md")]) + "</p>\n\n")
    a('<img src="assets/cabra-hero.jpg" alt="Cabra Beats" width="100%">\n\n')
    a('<img src="assets/logo.png" alt="Cabra Beats" width="180">\n\n')
    a(" ".join(f'<a href="#{an}"><img src="{U}nav-{k}-{n}.svg" alt="{lab}" height="44"></a>' for n, an, lab in zip(NAVK, ANCH, x["nav"])) + "\n\n")
    a(f"<h3>{YT.T[k]['tag']}</h3>\n\n")
    a(f'<a href="{DL}"><img src="{K.badge(x.get("dl", "Download" if k == "en" else "Descargar"), "Island Crew Suite · Mac", "FFB52E", "apple")}" alt="download"></a>\n\n')
    a(f'<img src="{U}ticker-{k}.svg" alt="status" width="100%">\n<img src="{U}pulse.svg" alt="" width="100%">\n\n</div>\n')
    H(1, "a-que"); a(x["what"] + f"\n\n> {x['note']}\n\n" + f'<img src="{U}stats-{k}.svg" alt="stats" width="100%">\n'); a(YT.yt_block(k))
    H(2, "a-func"); a("<table>\n" + "".join(f'<tr><td width="50%"><img src="{U}feature-{k}-{r+1}.svg" width="100%"></td><td width="50%"><img src="{U}feature-{k}-{r+2}.svg" width="100%"></td></tr>\n' for r in (0, 2, 4)) + "</table>\n")
    H(3, "a-flujo"); a(f'<img src="{U}pipeline-{k}.svg" alt="pipeline" width="100%">\n')
    a(YT.shots_block(k))
    m = x["mer"]
    H(4, "a-arq"); a(x["arch"] + f'\n\n```mermaid\nflowchart LR\n  W["🪟 {m[0]}"] --> S["⚙️ {m[1]}"]\n  S --> LY["✍️ {m[2]}"]\n  S --> MU["🎵 {m[3]}"]\n  S --> VO["🎤 {m[4]}"]\n  S --> CO["🖼️ {m[5]}"]\n  S --> VI["🎬 {m[6]}"]\n  S <--> LB[("📚 {m[7]}")]\n  VI --> YT["📤 {m[8]}"]\n```\n\n> 🔒 {x["sec_note"]}\n')
    H(5, "a-tec"); a('<p align="center">\n' + "\n".join(f'<img src="{K.badge(n, mm, c, l)}" alt="{n}">' for n, mm, c, l in STACK) + "\n</p>\n")
    H(6); a(f"{x['styles']}\n\n" + " · ".join(f"`{e}`" for e in estilos) + f"\n\n{x['langs']}\n")
    H(7); a(f"{x['inst']}\n\n{x['req']}\n\n{x['run']}\n")
    H(8, "a-lic"); a(x["lic"] + "\n")
    a(f'\n<img src="{U}pulse.svg" alt="" width="100%">\n\n<div align="center">\n\n<img src="scripts/cabra-recorte.png" width="200" alt="Cabra Beats">\n\n{x["credit"]}<br>\n**hola@islandcrew.es** · <b>{x["made"]}</b>\n\n</div>\n')
    return "".join(o)


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    svgs()
    for k, x in L.items():
        open(x["file"], "w", encoding="utf-8").write(build(k)); print("escrito", x["file"])
