#!/usr/bin/env python3
"""Puerta local de la Fábrica de canciones: crea música en TU Mac, sin la web (sin Vercel, sin Supabase, sin claves).
Reutiliza el motor que ya existe (scripts/fabrica-musica.py + ACE-Step). Gratis y sin conexión a la web.

  Interactivo:  python3 scripts/cancion-local.py
  Directo:      python3 scripts/cancion-local.py --titulo "Mar de Corralejo" --estilo hiphop --idioma es --tema "el mar y los amigos" --letra-ia
  Con tu letra: python3 scripts/cancion-local.py --titulo "Mi canción" --estilo pop --letra-archivo letra.txt

Requisitos: disco T5 EVO conectado (o MUSICA_DIR), ACE-Step instalado (la puerta lo arranca si no está) y, para --letra-ia, Ollama con algún modelo."""
import os, sys, json, time, shutil, subprocess, argparse, importlib.util, random, re, urllib.request as u

for _k in ("ISLANDCREW_URL", "CRON_SECRET"): os.environ.pop(_k, None)  # MODO LOCAL: el motor no habla con la web
AQUI = os.path.dirname(os.path.abspath(__file__))
ACE_URL = os.environ.get("ACESTEP_URL", "http://127.0.0.1:8001")
ACE_CMD = "bash -lc 'cd ~/IslandCrewAI/ACE-Step-1.5 && PATH=$HOME/.local/bin:$PATH ./start_api_server_macos.sh >> ~/IslandCrewAI/acestep.log 2>&1'"
OLLAMA = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
ESTILOS = {
    "hiphop": "hip hop boom bap, drums secos, bajo profundo, crujido de vinilo, rap con flow",
    "trap": "trap oscuro, 808 graves, hi-hats rápidos, rap melódico",
    "pop": "pop moderno, estribillo pegadizo, sintetizadores brillantes, voz clara",
    "rock": "rock, guitarras eléctricas, batería potente, voz enérgica",
    "reggaeton": "reggaeton, dembow, bajo marcado, voz urbana, ritmo bailable",
    "balada": "balada emotiva, piano, cuerdas suaves, voz sentida",
    "flamenco": "flamenco fusión, guitarra española, palmas, voz rasgada",
    "reggae": "reggae relajado, skank de guitarra, bajo cálido, voz suave",
    "electronica": "electrónica, house, sintetizadores, bombo constante, ambiente nocturno",
    "latino": "latino tropical, percusión, metales, ritmo de baile, voz alegre",
    "timple": "folk canario, timple, guitarra, ritmo isleño, voz cálida",
}
IDIOMAS = {"es": "español de España (puedes usar jerga canaria)", "es-ar": "español de Argentina (rioplatense: vos, che, pibe)", "en": "inglés", "it": "italiano", "de": "alemán", "pt": "portugués", "fr": "francés"}

def vivo(url):
    try: u.urlopen(url, timeout=3); return True
    except u.HTTPError: return True  # responde (aunque sea 404): el servidor está en marcha
    except Exception: return False

def asegurar_acestep():
    if vivo(ACE_URL): return
    print("Arrancando ACE-Step (la primera vez puede tardar 1-3 minutos)…", flush=True)
    subprocess.Popen(ACE_CMD, shell=True)
    for _ in range(60):
        time.sleep(5)
        if vivo(ACE_URL): print("ACE-Step listo."); return
    sys.exit("ACE-Step no arrancó. Mira ~/IslandCrewAI/acestep.log")

def comando_ollama():
    """Cómo arrancar Ollama en este Mac (igual que el trabajador): OLLAMA_CMD, la app de Ollama o «ollama serve». None si no está instalado."""
    import shlex
    if os.environ.get("OLLAMA_CMD"): return os.environ["OLLAMA_CMD"]
    for ap in ("/Applications/Ollama.app", os.path.expanduser("~/Applications/Ollama.app")):
        if os.path.isdir(ap): return "open -a " + shlex.quote(ap)
    for b in (shutil.which("ollama"), "/opt/homebrew/bin/ollama", "/usr/local/bin/ollama"):
        if b and os.path.isfile(b): return shlex.quote(b) + " serve"
    return None

def dir_modelos():
    """Carpeta con los modelos de Ollama: OLLAMA_MODELS, ~/.islandcrew-env o el disco extraíble (T5 EVO). Es la que tiene una subcarpeta «manifests»."""
    import glob
    cand = [os.environ.get("OLLAMA_MODELS", "")]
    try:
        for l in open(os.path.expanduser("~/.islandcrew-env"), encoding="utf8"):
            if "OLLAMA_MODELS" in l and "=" in l: cand.append(l.split("=", 1)[1].strip().strip("'\""))
    except Exception: pass
    for v in glob.glob("/Volumes/*"):
        cand += [v + "/IslandCrewAI/ollama/models", v + "/IslandCrewAI/ollama", v + "/IslandCrewAI/modelos/ollama", v + "/ollama/models", v + "/ollama", v + "/.ollama/models", v + "/IslandCrewAI/.ollama/models"]
        cand += glob.glob(v + "/*/*ollama*/models") + glob.glob(v + "/*/*ollama*") + glob.glob(v + "/*ollama*/models") + glob.glob(v + "/*ollama*")
    for c in cand:
        c = os.path.expanduser(c or "")
        if c and os.path.isdir(os.path.join(c, "manifests")): return c
        if c and os.path.isdir(os.path.join(c, "models", "manifests")): return os.path.join(c, "models")
    return None

def modelo_ollama():
    if os.environ.get("OLLAMA_MODEL"): return os.environ["OLLAMA_MODEL"]
    global OLLAMA
    def tags():
        try: return json.load(u.urlopen(OLLAMA + "/api/tags", timeout=5)).get("models") or []
        except Exception: return None
    md = dir_modelos(); m = tags()
    if md and not m:  # los modelos están en otro disco: se arranca un Ollama PROPIO (puerto 11435) apuntando a esa carpeta, sin tocar el que ya hubiera
        exe = next((b for b in (shutil.which("ollama"), "/opt/homebrew/bin/ollama", "/usr/local/bin/ollama", "/Applications/Ollama.app/Contents/Resources/ollama") if b and os.path.isfile(b)), None)
        if not exe: sys.exit(f"Encuentro tus modelos en {md} pero no el programa «ollama». Instálalo (https://ollama.com/download).")
        OLLAMA = "http://127.0.0.1:11435"
        if tags() is None:
            print(f"Arrancando Ollama con tus modelos de {md}…", flush=True)
            subprocess.Popen([exe, "serve"], env={**os.environ, "OLLAMA_MODELS": md, "OLLAMA_HOST": "127.0.0.1:11435"}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            for _ in range(24):
                time.sleep(5)
                if tags() is not None: break
        m = tags()
        if m is None: sys.exit("Ollama no arrancó con la carpeta de modelos del disco extraíble.")
    elif m is None:  # no responde y no hay carpeta externa: se intenta arrancar el normal
        cmd = comando_ollama()
        if not cmd: sys.exit("Ollama no está instalado en este Mac. Instálalo (https://ollama.com/download) o usa --letra-archivo con tu propia letra.")
        print("Arrancando Ollama…", flush=True); subprocess.Popen(cmd, shell=True)
        for _ in range(24):
            time.sleep(5); m = tags()
            if m is not None: break
        if m is None: sys.exit("Ollama no arrancó. Ábrelo a mano (app Ollama) y repite el comando.")
    if not m: sys.exit("Ollama funciona pero no encuentro modelos. Dime dónde están: ejecuta  find /Volumes -maxdepth 4 -name manifests 2>/dev/null  — o usa --letra-archivo con tu propia letra.")
    print("Modelos encontrados:", ", ".join(x["name"] for x in m)[:200]); return m[0]["name"]

def letra_con_ollama(titulo, estilo, idioma, tema, corta, idioma_txt=None, guia=None, rap=False):
    mod = modelo_ollama()
    if not mod: sys.exit("No encuentro Ollama con modelos. Arráncalo (ollama serve) y descarga uno (p. ej. ollama pull llama3.2), o usa --letra-archivo.")
    secc = ("[Verse 1], [Chorus], [Verse 2], [Chorus], [Verse 3], [Outro]" if rap else "[Verse 1], [Chorus], [Verse 2], [Chorus], [Outro]") if corta else "[Verse 1], [Pre-Chorus], [Chorus], [Verse 2], [Pre-Chorus], [Chorus], [Bridge], [Chorus], [Outro]"
    pr = (f"Eres un compositor de éxitos virales. Escribe la letra de una canción ORIGINAL titulada «{titulo}», estilo {estilo}, escrita en {idioma_txt or IDIOMAS.get(idioma, idioma)}. "
          f"PETICIÓN DEL CLIENTE (lo más importante: respétala al pie de la letra: nombres, ocasión, detalles y tono): {tema or 'libre, con una historia concreta y emoción real'}.\n"
          "OBJETIVO: una canción con potencial comercial real, de las que la gente repite y comparte; que suene a canción de radio actual del género pedido, no a poema.\n"
          "REGLAS PARA QUE SEA PEGADIZA Y VIRAL:\n"
          "1) La primera línea debe enganchar de golpe (una imagen, una confesión o una pregunta que obligue a seguir escuchando).\n"
          "2) El estribillo es corto (2 a 4 líneas), con una frase gancho fácil de cantar y recordar, que repite el título o su idea; se repite IGUAL cada vez.\n"
          + ("3) RAP REAL: versos largos de 8 a 12 líneas de 12 a 16 sílabas, con rimas internas y encadenadas, flow con cambios de ritmo y punchlines; el estribillo es un hook corto cantado.\n" if rap else "3) Versos de 4 líneas cortas (6 a 9 sílabas), con rima clara y ritmo natural al hablar.\n") +
          "4) Imágenes concretas y sensoriales (lugares, objetos, gestos), emoción real, nada de frases vacías ni clichés.\n"
          "5) Un giro o sorpresa en el puente que cambie el sentido del estribillo.\n"
          "6) Una línea final memorable para el cierre. Sin nombres de artistas reales ni marcas.\n"
          "7) Si la petición nombra a una persona (cumpleaños, amigo, familiar, pareja, homenaje a alguien que ya no está), usa su nombre varias veces, incluido el estribillo, con detalles afectivos concretos; tono alegre si es fiesta, emotivo y luminoso si es recuerdo. No inventes hechos graves ni datos que no te den.\n"
          "8) El título aparece en el estribillo. Evita rimas obvias y palabras de relleno.\n"
          + (f"GUÍA DE ESTILO OBLIGATORIA (la letra debe sonar al género pedido): {guia}\n" if guia else "") + f"Usa estas secciones con sus etiquetas entre corchetes, en este orden: {secc}. Devuelve SOLO la letra, sin explicaciones ni comillas ni comentarios.")
    print(f"Escribiendo la letra con Ollama ({mod})…", flush=True)
    t = ""
    for _intento in range(2):
        r = json.load(u.urlopen(u.Request(OLLAMA + "/api/generate", json.dumps({"model": mod, "prompt": pr, "stream": False, "keep_alive": "30m", "options": {"temperature": 0.9, "num_predict": 1500 if rap else 900}}).encode(), {"Content-Type": "application/json"}), timeout=900))
        t = (r.get("response") or "").strip(); t = re.sub(r"^```\w*\n|```$", "", t).strip()
        if "[" in t: t = t[t.index("["):]  # quita introducciones tipo «Aquí tienes la letra»
        if len(t) >= 60: break
    if "[" not in t: t = "[Verse 1]\n" + t
    if len(t) < 60: sys.exit("Ollama devolvió una letra demasiado corta. Prueba otra vez o usa --letra-archivo.")
    return t

FUENTES = {}  # título -> [(titular, medio, enlace)] usados como inspiración
def _gen(mod, pr, temp=0.9, n=900, t=900):
    r = json.load(u.urlopen(u.Request(OLLAMA + "/api/generate", json.dumps({"model": mod, "prompt": pr, "stream": False, "keep_alive": "30m", "options": {"temperature": temp, "num_predict": n}}).encode(), {"Content-Type": "application/json"}), timeout=t))
    return (r.get("response") or "").strip()
def _solo_letra(t):
    t = re.sub(r"^```\w*\n|```$", "", (t or "").strip()).strip()
    return t[t.index("["):] if "[" in t else t
def actualidad(consulta, n=5):
    """Titulares reales de Google Noticias (gratis, sin clave). Devuelve [(titular, medio, enlace)]; vacío si no hay internet."""
    import urllib.parse, xml.etree.ElementTree as ET
    try:
        x = u.urlopen(u.Request("https://news.google.com/rss/search?q=" + urllib.parse.quote(consulta or "tecnología") + "&hl=es&gl=ES&ceid=ES:es", headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read(); out = []
        for it in ET.fromstring(x).iter("item"):
            tt = (it.findtext("title") or "").strip(); out.append((tt, (it.findtext("source") or "").strip(), (it.findtext("link") or "").strip()))
            if len(out) >= n: break
        return [o for o in out if o[0]]
    except Exception: return []
PROHIBIDAS = "destino, universo, heridas, estrellas, sombras, fuego, alas, infinito, volar, eterno, alma gemela, susurros, latidos, cielo, brillar, sueños, horizonte, llama"
def letra_poetica(titulo, estilo, idioma, tema, corta, idioma_txt=None, guia=None, rap=False, con_actualidad=False):
    """Letra en 3 pasadas: 1) concepto + banco de imágenes, 2) borrador, 3) edición crítica. Opcional: titulares reales como inspiración (sin inventar datos)."""
    mod = modelo_ollama()
    if not mod: sys.exit("No encuentro Ollama con modelos.")
    leng = idioma_txt or IDIOMAS.get(idioma, idioma); hechos = ""; FUENTES.pop(titulo, None)
    if con_actualidad:
        kw = _gen(mod, f"Dame de 2 a 4 palabras clave para buscar noticias actuales relacionadas con esta idea de canción: «{tema or titulo}». Responde SOLO con las palabras, sin comillas.", 0.3, 20, 120).split("\n")[0].strip(" \"«».") or "tecnología"
        fu = actualidad(kw)
        if fu:
            FUENTES[titulo] = fu; print(f"Actualidad ({kw}): {len(fu)} titulares reales.", flush=True)
            hechos = "HECHOS REALES DE HOY (titulares tal como los publican los medios; úsalos solo como inspiración, convertidos en imagen o metáfora; NO añadas datos, cifras ni declaraciones que no estén aquí):\n" + "\n".join(f"- {a} ({b})" for a, b, _ in fu) + "\n"
    secc = ("[Verse 1], [Chorus], [Verse 2], [Chorus], [Verse 3], [Outro]" if rap else "[Verse 1], [Chorus], [Verse 2], [Chorus], [Outro]") if corta else "[Verse 1], [Pre-Chorus], [Chorus], [Verse 2], [Pre-Chorus], [Chorus], [Bridge], [Chorus], [Outro]"
    base = f"Canción ORIGINAL titulada «{titulo}», estilo {estilo}, en {leng}. PETICIÓN DEL CLIENTE (respétala: nombres, ocasión, detalles, tono): {tema or 'libre'}.\n"
    print("Poeta 1/3 · Pensando qué quiere decir la canción y reuniendo imágenes…", flush=True)
    plan = _gen(mod, "Eres un poeta y letrista profesional. Todavía NO escribas versos. " + base + hechos +
        "Responde con este formato breve (máximo 250 palabras):\nCONCEPTO: qué quiere decir (una frase)\nPUNTO DE VISTA: quién habla y a quién\nIDEA DEL ESTRIBILLO: la frase gancho\nEL OYENTE SIENTE: ...\nIMÁGENES (8): objetos, lugares y gestos concretos y sensoriales, nada abstracto\nMETÁFORAS NUEVAS (5): una idea abstracta convertida en algo de la vida actual (pantallas, notificaciones, ciudad, trabajo, dinero, tiempo), con una comparación que no sea un cliché\n"
        f"Prohibido usar: {PROHIBIDAS}.", 0.95, 600)
    print("Poeta 2/3 · Escribiendo el borrador…", flush=True)
    reglas = ("RAP: versos de 8 a 12 líneas de 12 a 16 sílabas, rimas internas y encadenadas, cadencia con silencios y remates; el estribillo es un hook corto." if rap else "Versos de 4 líneas cantables (6 a 10 sílabas), rima natural (consonante, asonante o interna, sin forzarla), acentos naturales del idioma.")
    bor = _solo_letra(_gen(mod, "Eres un poeta y letrista profesional. Con este plan, escribe la letra completa.\n" + base + "PLAN:\n" + plan + "\n"
        "REGLAS: empieza por tener algo que decir, no por rimar; la primera línea engancha; los versos cuentan una historia que avanza (no repiten el estribillo); el estribillo es corto (2 a 4 líneas), memorable, repite el título o su idea y es IGUAL cada vez; el puente trae una revelación o un giro; imágenes concretas en vez de frases profundas vacías; ningún verso de relleno; sin nombres de artistas ni marcas. "
        + reglas + (f" GUÍA DE ESTILO: {guia}." if guia else "") + f" Prohibido: {PROHIBIDAS}. Etiquetas entre corchetes en este orden: {secc}. Devuelve SOLO la letra.", 0.9, 1500 if rap else 900))
    if len(bor) < 60 or "[" not in bor: print("El borrador salió corto; uso el método normal.", flush=True); return letra_con_ollama(titulo, estilo, idioma, tema, corta, idioma_txt, guia, rap)
    print("Poeta 3/3 · Editor crítico: quitando clichés y versos flojos…", flush=True)
    ed = _solo_letra(_gen(mod, "Eres un editor literario exigente. Esta es una letra BORRADOR. Mejórala: cambia clichés y frases genéricas por imágenes concretas, elimina versos de relleno, sustituye abstracciones por escenas, comprueba que se pueda cantar con fluidez, y no fuerces rimas. "
        f"Mantén exactamente las mismas etiquetas de sección y su orden, el estribillo igual en cada repetición y el título dentro del estribillo; no cambies la longitud más de un 10 %. Prohibido: {PROHIBIDAS}. Devuelve SOLO la letra final, sin comentarios.\n\nLETRA:\n" + bor, 0.7, 1500 if rap else 900))
    fin = ed if ("[" in ed and 0.6 * len(bor) <= len(ed) <= 1.5 * len(bor)) else bor
    malas = sorted({m.lower() for m in re.findall(r"\b(" + "|".join(re.escape(x.strip()) for x in PROHIBIDAS.split(",")).replace("volar", "vuel\\w+|volar") + r")\b", fin, re.I)})
    if malas:
        print("Poeta · Cambiando palabras gastadas:", ", ".join(malas), flush=True)
        r2 = _solo_letra(_gen(mod, f"Reescribe SOLO los versos de esta letra que contengan estas palabras gastadas: {', '.join(malas)}. Sustitúyelas por imágenes concretas y nuevas (objetos, lugares, gestos), sin cambiar el sentido, la rima, las etiquetas ni el resto de versos. Devuelve la letra completa.\n\nLETRA:\n" + fin, 0.7, 1500 if rap else 900))
        if "[" in r2 and 0.8 * len(fin) <= len(r2) <= 1.25 * len(fin): fin = r2
    return fin

def preguntar(txt, defecto=""):
    r = input(f"{txt}" + (f" [{defecto}]" if defecto else "") + ": ").strip()
    return r or defecto

def main():
    ap = argparse.ArgumentParser(description="Crea una canción en tu Mac sin la web.")
    ap.add_argument("--titulo"); ap.add_argument("--estilo", help="uno de: " + ", ".join(ESTILOS) + " (o texto libre)"); ap.add_argument("--idioma", choices=list(IDIOMAS))
    ap.add_argument("--tema"); ap.add_argument("--letra-archivo"); ap.add_argument("--letra-ia", action="store_true"); ap.add_argument("--instrumental", action="store_true")
    ap.add_argument("--duracion", type=int, help="segundos (20-240); por defecto 120"); ap.add_argument("--bpm", type=int); ap.add_argument("--n", type=int, default=1, help="cuántas versiones distintas")
    a = ap.parse_args()
    inter = not (a.titulo and a.estilo)
    titulo = a.titulo or preguntar("Título de la canción", "Sin título " + time.strftime("%H%M"))
    estilo = a.estilo or preguntar("Estilo (" + ", ".join(ESTILOS) + " o texto libre)", "pop")
    idioma = a.idioma or (preguntar("Idioma (" + ", ".join(IDIOMAS) + ")", "es") if inter else "es")
    tema = a.tema if a.tema is not None else (preguntar("Tema o idea (opcional)") if inter else "")
    duracion = min(240, max(20, a.duracion or 120)); bpm = a.bpm or 0
    if a.letra_archivo: letra = open(os.path.expanduser(a.letra_archivo), encoding="utf8").read().strip()
    elif a.instrumental: letra = "[Instrumental]"
    elif a.letra_ia or (inter and preguntar("¿Escribo la letra con IA local (Ollama)? s/n", "s").lower().startswith("s")): letra = letra_con_ollama(titulo, estilo, idioma, tema, duracion <= 100)
    else: sys.exit("Falta la letra: usa --letra-ia, --letra-archivo o --instrumental.")
    tags = ESTILOS.get(estilo.lower(), estilo)
    spec = importlib.util.spec_from_file_location("fm", os.path.join(AQUI, "fabrica-musica.py")); fm = importlib.util.module_from_spec(spec); spec.loader.exec_module(fm)
    if fm.SALIDA.startswith("/Volumes/") and not os.path.isdir("/".join(fm.SALIDA.split("/")[:3])): sys.exit("El disco T5 EVO no está conectado: conéctalo (o define MUSICA_DIR).")
    asegurar_acestep()
    ok = 0
    for i in range(1, a.n + 1):
        pet = {"prompt": ". ".join(x for x in [tags, (f"{bpm} BPM" if bpm else ""), "instrumental, sin voz" if a.instrumental else "", f"idioma {IDIOMAS.get(idioma, idioma)}", tema] if x), "lyrics": letra, "vocal_language": idioma,
               "audio_duration": duracion, "thinking": False, "audio_format": "wav", "batch_size": 1, "seed": random.randint(1, 2**31 - 1), "use_random_seed": False,
               "meta": {"titulo": titulo if a.n == 1 else f"{titulo} (v{i})", "estilo": estilo.lower().replace(" ", "-")[:30], "formato": "cancion", "idioma": idioma, "marca": ""}}
        if bpm: pet["bpm"] = bpm
        if fm.generar(pet, f"{i}/{a.n}"): ok += 1; salida(fm.ULTIMA_RUTA, pet["meta"]["titulo"], estilo, idioma)
    print(f"\nHecho: {ok}/{a.n} canciones en {fm.SALIDA}")

def salida(ruta, titulo, estilo, idioma):
    if not ruta or not os.path.exists(ruta): return
    mp3 = ruta[:-4] + ".mp3"
    if shutil.which("ffmpeg") and not os.path.exists(mp3):
        import tempfile; d = tempfile.mkdtemp(prefix="cl-")  # macOS puede negar ffmpeg en discos externos: se convierte en local y se copia
        try:
            shutil.copyfile(ruta, d + "/a.wav")
            if subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", d + "/a.wav", "-codec:a", "libmp3lame", "-b:a", "192k", d + "/a.mp3"]).returncode == 0: shutil.copyfile(d + "/a.mp3", mp3)
        finally: shutil.rmtree(d, ignore_errors=True)
    ficha = ruta[:-4] + "-ficha.txt"
    open(ficha, "w", encoding="utf8").write(f"Título: {titulo}\nEstilo: {estilo} · Idioma: {idioma}\nCreada: {time.strftime('%d/%m/%Y %H:%M')}\nCreación asistida por IA · Maximiliano Olmos Sánchez · Island Crew\n"
        "Todos los derechos reservados. Para usarla: hola@islandcrew.es\nNº de pieza y de licencia: pendientes (se asignan al registrarla en la web de Island Crew).\n")
    print("Audio:", mp3 if os.path.exists(mp3) else ruta, "\nFicha:", ficha)

if __name__ == "__main__": main()
