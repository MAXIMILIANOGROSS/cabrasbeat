<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-00D9FF?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="assets/ui/hero-es.svg" alt="CABRA BEATS" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-cabrasbeat&label=%F0%9F%91%81%20VISITAS&color=00d4ff&style=for-the-badge" alt="VISITAS"></p>
<!-- contador:fin -->

<img src="assets/logo.png" alt="Cabra Beats" width="180">

<a href="#a-que"><img src="assets/ui/nav-es-que.svg" alt="QUÉ ES" height="44"></a> <a href="#a-func"><img src="assets/ui/nav-es-func.svg" alt="FUNCIONES" height="44"></a> <a href="#a-flujo"><img src="assets/ui/nav-es-flujo.svg" alt="FLUJO" height="44"></a> <a href="#a-arq"><img src="assets/ui/nav-es-arq.svg" alt="ARQUITECTURA" height="44"></a> <a href="#a-tec"><img src="assets/ui/nav-es-tec.svg" alt="TECNOLOGÍA" height="44"></a> <a href="#a-lic"><img src="assets/ui/nav-es-lic.svg" alt="LICENCIA" height="44"></a>

<h3>Música original con IA para negocios y cualquier proyecto: canción, portada, videoclip y YouTube, todo en tu Mac.</h3>

<a href="https://github.com/maximiliano-olmos-developer/island-crew-downloads"><img src="https://img.shields.io/badge/Descargar-Island%20Crew%20Suite%20%C2%B7%20Mac-FFB52E?style=for-the-badge&labelColor=07132D&logo=apple&logoColor=white" alt="download"></a>

<img src="assets/ui/ticker-es.svg" alt="status" width="100%">
<img src="assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-que"></a>

<img src="assets/ui/section-es-1.svg" alt="QUÉ ES" width="100%">

## 🎧 Qué es

**Cabra Beats** es el software de creación musical de **Island Crew** para negocios (restaurantes, bares, cafeterías…) y todo tipo de proyectos. Es una app de escritorio para Mac, con ventana nativa en Swift y servidor Python local, que escribe la letra, crea la música, diseña la portada, monta el videoclip y lo sube a YouTube.

> Funciona en tu Mac y gratis. La voz clonada (RVC) es **solo para tu propia voz o la de personas que te hayan dado permiso**.

<img src="assets/ui/stats-es.svg" alt="stats" width="100%">

<a id="a-func"></a>

<img src="assets/ui/section-es-2.svg" alt="QUÉ HACE" width="100%">

## ⚡ Qué hace

<table>
<tr><td width="50%"><img src="assets/ui/feature-es-1.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-es-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-es-3.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-es-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-es-5.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-es-6.svg" width="100%"></td></tr>
</table>

<a id="a-flujo"></a>

<img src="assets/ui/section-es-3.svg" alt="FLUJO" width="100%">

## 🔁 Flujo

<img src="assets/ui/pipeline-es.svg" alt="pipeline" width="100%">

<a id="a-arq"></a>

<img src="assets/ui/section-es-4.svg" alt="ARQUITECTURA" width="100%">

## 🏗️ Arquitectura

La ventana nativa (Swift) abre la interfaz servida por `cabra-beats-app.py` solo en `127.0.0.1` y con un token por sesión. El servidor coordina los motores locales y guarda la biblioteca en el disco de datos.

```mermaid
flowchart LR
  W["🪟 Ventana nativa<br>Swift"] --> S["⚙️ cabra-beats-app.py<br>servidor local + token"]
  S --> LY["✍️ Letras<br>Ollama"]
  S --> MU["🎵 Música<br>ACE-Step :8001"]
  S --> VO["🎤 Voz<br>Gemini TTS · RVC"]
  S --> CO["🖼️ Portada<br>Pillow"]
  S --> VI["🎬 Videoclip<br>FFmpeg"]
  S <--> LB[("📚 Biblioteca<br>huellas · fichas")]
  VI --> YT["📤 YouTube<br>Data API"]
```

> 🔒 Los secretos de YouTube (`client_secret.json`, `token.json`) viven solo en `~/IslandCrewAI/youtube/` y **no** están en este repositorio. Las subidas salen como **privadas** y con contenido sintético declarado.

<div align="center"><img src="assets/video.webp" alt="CABRA BEATS" width="100%"></div>

<!-- crew:inicio -->

## 🐐 La Crew

<p align="center"><i>Las cabras de Island Crew, en la barra</i></p>

<table>
<tr><td width="33%" align="center"><img src="assets/crew/cabra-curriculums.jpg" alt="Revisando currículums" width="100%"><br><sub><b>Revisando currículums</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-presenta.jpg" alt="Te presenta Island Crew" width="100%"><br><sub><b>Te presenta Island Crew</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-encargada.jpg" alt="La encargada del local" width="100%"><br><sub><b>La encargada del local</b></sub></td></tr>
</table>

<!-- crew:fin -->


<a id="a-tec"></a>

<img src="assets/ui/section-es-5.svg" alt="TECNOLOGÍA" width="100%">

## 🛠️ Tecnología

<p align="center">
<img src="https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&labelColor=07132D&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Swift-native%20window-F05138?style=for-the-badge&labelColor=07132D&logo=swift&logoColor=white" alt="Swift">
<img src="https://img.shields.io/badge/ACE-Step-1.5%20%C2%B7%20music-FFB52E?style=for-the-badge&labelColor=07132D" alt="ACE-Step">
<img src="https://img.shields.io/badge/Ollama-local%20lyrics-00D9FF?style=for-the-badge&labelColor=07132D&logo=ollama&logoColor=white" alt="Ollama">
<img src="https://img.shields.io/badge/Gemini-TTS%20accents-873DFF?style=for-the-badge&labelColor=07132D&logo=googlegemini&logoColor=white" alt="Gemini">
<img src="https://img.shields.io/badge/RVC-own%20voice-FF6B47?style=for-the-badge&labelColor=07132D" alt="RVC">
<img src="https://img.shields.io/badge/FFmpeg-video%20clips-007808?style=for-the-badge&labelColor=07132D&logo=ffmpeg&logoColor=white" alt="FFmpeg">
<img src="https://img.shields.io/badge/Pillow-covers-00D9FF?style=for-the-badge&labelColor=07132D" alt="Pillow">
<img src="https://img.shields.io/badge/YouTube-Data%20API%20v3-FF0000?style=for-the-badge&labelColor=07132D&logo=youtube&logoColor=white" alt="YouTube">
<img src="https://img.shields.io/badge/macOS-Apple%20silicon-000000?style=for-the-badge&labelColor=07132D&logo=apple&logoColor=white" alt="macOS">
</p>

<img src="assets/ui/section-es-6.svg" alt="ESTILOS E IDIOMAS" width="100%">

## 🎚️ Estilos e idiomas

Catálogo base (se combinan entre sí):

`Afrobeat` · `Balada pop` · `Electrónica house` · `Flamenco pop` · `Hip hop boom bap` · `Hip hop drill` · `Hip hop melódico` · `Hip hop old school` · `Indie folk` · `Lo-fi hip hop` · `Pop tropical` · `Reggae` · `Reguetón` · `Rock` · `Trap`

Idiomas principales: **español, inglés, italiano y alemán**; acentos de España, Canarias, Argentina y más.

<img src="assets/ui/section-es-7.svg" alt="INSTALAR Y USAR" width="100%">

## 🚀 Instalar y usar

**Descarga gratuita** dentro de la Island Crew Suite para Mac: **[island-crew-downloads](https://github.com/maximiliano-olmos-developer/island-crew-downloads)**.

Requisitos: Mac con chip Apple, 16 GB de memoria y unos 30 GB libres en un disco APFS para los motores (se descargan de sus webs oficiales).

Desde el código: `bash scripts/app-nativa/construir.sh` construye el icono; `scripts/cabra-beats-lanzar.sh` lo abre y `scripts/cabra-beats-parar.sh` lo detiene.

<a id="a-lic"></a>

<img src="assets/ui/section-es-8.svg" alt="LICENCIA" width="100%">

## 📜 Licencia

Obra original de [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) creada con Cabra Beats, software de Island Crew Marketing. **Todos los derechos reservados.** Para usar la música o el software, escribe a **hola@islandcrew.es**.

<img src="assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

<img src="scripts/cabra-recorte.png" width="200" alt="Cabra Beats">

Creado por **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** para Island Crew Marketing<br>
**hola@islandcrew.es** · <b>Hecho en Canarias 🌴</b>

</div>
