<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-00D9FF?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="assets/ui/hero-en.svg" alt="CABRA BEATS" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-cabrasbeat&label=%F0%9F%91%81%20VIEWS&color=00d4ff&style=for-the-badge" alt="VIEWS"></p>
<!-- contador:fin -->

<img src="assets/logo.png" alt="Cabra Beats" width="180">

<a href="#a-que"><img src="assets/ui/nav-en-que.svg" alt="WHAT IT IS" height="44"></a> <a href="#a-func"><img src="assets/ui/nav-en-func.svg" alt="FEATURES" height="44"></a> <a href="#a-flujo"><img src="assets/ui/nav-en-flujo.svg" alt="WORKFLOW" height="44"></a> <a href="#a-arq"><img src="assets/ui/nav-en-arq.svg" alt="ARCHITECTURE" height="44"></a> <a href="#a-tec"><img src="assets/ui/nav-en-tec.svg" alt="TECH STACK" height="44"></a> <a href="#a-lic"><img src="assets/ui/nav-en-lic.svg" alt="LICENSE" height="44"></a>

<h3>Original AI music for businesses and any project: song, cover, music video and YouTube, all on your Mac.</h3>

<a href="https://github.com/maximiliano-olmos-developer/island-crew-downloads"><img src="https://img.shields.io/badge/Download-Island%20Crew%20Suite%20%C2%B7%20Mac-FFB52E?style=for-the-badge&labelColor=07132D&logo=apple&logoColor=white" alt="download"></a>

<img src="assets/ui/ticker-en.svg" alt="status" width="100%">
<img src="assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-que"></a>

<img src="assets/ui/section-en-1.svg" alt="WHAT IT IS" width="100%">

## 🎧 What it is

**Cabra Beats** is **Island Crew**'s music creation software for businesses (restaurants, bars, cafés…) and any kind of project. It is a Mac desktop app, with a native Swift window and a local Python server, that writes the lyrics, makes the music, designs the cover, builds the music video and uploads it to YouTube.

> It runs on your Mac and costs nothing. Voice cloning (RVC) is **only for your own voice or people who gave you permission**.

<img src="assets/ui/stats-en.svg" alt="stats" width="100%">

<a id="a-func"></a>

<img src="assets/ui/section-en-2.svg" alt="WHAT IT DOES" width="100%">

## ⚡ What it does

<table>
<tr><td width="50%"><img src="assets/ui/feature-en-1.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-en-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-en-3.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-en-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-en-5.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-en-6.svg" width="100%"></td></tr>
</table>

<a id="a-flujo"></a>

<img src="assets/ui/section-en-3.svg" alt="WORKFLOW" width="100%">

## 🔁 Workflow

<img src="assets/ui/pipeline-en.svg" alt="pipeline" width="100%">

<a id="a-arq"></a>

<img src="assets/ui/section-en-4.svg" alt="ARCHITECTURE" width="100%">

## 🏗️ Architecture

The native window (Swift) opens the interface served by `cabra-beats-app.py` on `127.0.0.1` only, with a per-session token. The server coordinates the local engines and keeps the library on the data disk.

```mermaid
flowchart LR
  W["🪟 Native window<br>Swift"] --> S["⚙️ cabra-beats-app.py<br>local server + token"]
  S --> LY["✍️ Lyrics<br>Ollama"]
  S --> MU["🎵 Music<br>ACE-Step :8001"]
  S --> VO["🎤 Voice<br>Gemini TTS · RVC"]
  S --> CO["🖼️ Cover<br>Pillow"]
  S --> VI["🎬 Music video<br>FFmpeg"]
  S <--> LB[("📚 Library<br>fingerprints · credits")]
  VI --> YT["📤 YouTube<br>Data API"]
```

> 🔒 YouTube secrets (`client_secret.json`, `token.json`) live only in `~/IslandCrewAI/youtube/` and are **not** in this repository. Uploads go out as **private** with synthetic content declared.

<div align="center"><img src="assets/video.webp" alt="CABRA BEATS" width="100%"></div>

<!-- crew:inicio -->

## 🐐 The Crew

<p align="center"><i>The Island Crew goats, behind the bar</i></p>

<table>
<tr><td width="33%" align="center"><img src="assets/crew/cabra-curriculums.jpg" alt="Reviewing CVs" width="100%"><br><sub><b>Reviewing CVs</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-presenta.jpg" alt="Island Crew introduces itself" width="100%"><br><sub><b>Island Crew introduces itself</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-encargada.jpg" alt="The venue manager" width="100%"><br><sub><b>The venue manager</b></sub></td></tr>
</table>

<!-- crew:fin -->


<a id="a-tec"></a>

<img src="assets/ui/section-en-5.svg" alt="TECH STACK" width="100%">

## 🛠️ Tech stack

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

<img src="assets/ui/section-en-6.svg" alt="STYLES & LANGUAGES" width="100%">

## 🎚️ Styles & languages

Base catalogue (styles can be blended):

`Afrobeat` · `Balada pop` · `Electrónica house` · `Flamenco pop` · `Hip hop boom bap` · `Hip hop drill` · `Hip hop melódico` · `Hip hop old school` · `Indie folk` · `Lo-fi hip hop` · `Pop tropical` · `Reggae` · `Reguetón` · `Rock` · `Trap`

Main languages: **Spanish, English, Italian and German**; accents from Spain, the Canary Islands, Argentina and more.

<img src="assets/ui/section-en-7.svg" alt="INSTALL & RUN" width="100%">

## 🚀 Install & run

**Free download** inside the Island Crew Suite for Mac: **[island-crew-downloads](https://github.com/maximiliano-olmos-developer/island-crew-downloads)**.

Requirements: Apple silicon Mac, 16 GB of memory and about 30 GB free on an APFS disk for the engines (downloaded from their official sites).

From source: `bash scripts/app-nativa/construir.sh` builds the icon; `scripts/cabra-beats-lanzar.sh` opens it and `scripts/cabra-beats-parar.sh` stops it.

<a id="a-lic"></a>

<img src="assets/ui/section-en-8.svg" alt="LICENSE" width="100%">

## 📜 License

Original work by [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/), created with Cabra Beats, software by Island Crew Marketing. **All rights reserved.** To use the music or the software, write to **hola@islandcrew.es**.

<img src="assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

<img src="scripts/cabra-recorte.png" width="200" alt="Cabra Beats">

Created by **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** for Island Crew Marketing<br>
**hola@islandcrew.es** · <b>Made in the Canary Islands 🌴</b>

</div>
