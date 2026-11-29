<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-00D9FF?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="assets/ui/hero-de.svg" alt="CABRA BEATS" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-cabrasbeat&label=%F0%9F%91%81%20AUFRUFE&color=00d4ff&style=for-the-badge" alt="AUFRUFE"></p>
<!-- contador:fin -->

<img src="assets/logo.png" alt="Cabra Beats" width="180">

<a href="#a-que"><img src="assets/ui/nav-de-que.svg" alt="WAS ES IST" height="44"></a> <a href="#a-func"><img src="assets/ui/nav-de-func.svg" alt="FUNKTIONEN" height="44"></a> <a href="#a-flujo"><img src="assets/ui/nav-de-flujo.svg" alt="ABLAUF" height="44"></a> <a href="#a-arq"><img src="assets/ui/nav-de-arq.svg" alt="ARCHITEKTUR" height="44"></a> <a href="#a-tec"><img src="assets/ui/nav-de-tec.svg" alt="TECHNOLOGIE" height="44"></a> <a href="#a-lic"><img src="assets/ui/nav-de-lic.svg" alt="LIZENZ" height="44"></a>

<h3>Originale KI-Musik für Betriebe und jedes Projekt: Song, Cover, Musikvideo und YouTube, alles auf deinem Mac.</h3>

<a href="https://github.com/maximiliano-olmos-developer/island-crew-downloads"><img src="https://img.shields.io/badge/Herunterladen-Island%20Crew%20Suite%20%C2%B7%20Mac-FFB52E?style=for-the-badge&labelColor=07132D&logo=apple&logoColor=white" alt="download"></a>

<img src="assets/ui/ticker-de.svg" alt="status" width="100%">
<img src="assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-que"></a>

<img src="assets/ui/section-de-1.svg" alt="WAS ES IST" width="100%">

## 🎧 Was es ist

**Cabra Beats** ist die Musiksoftware von **Island Crew** für Betriebe (Restaurants, Bars, Cafés …) und jede Art von Projekt. Es ist eine Desktop-App für den Mac mit nativem Swift-Fenster und lokalem Python-Server, die den Text schreibt, die Musik macht, das Cover gestaltet, das Musikvideo baut und es auf YouTube hochlädt.

> Es läuft auf deinem Mac und kostet nichts. Das Klonen von Stimmen (RVC) ist **nur für deine eigene Stimme oder für Personen, die dir die Erlaubnis gegeben haben**.

<img src="assets/ui/stats-de.svg" alt="stats" width="100%">

<a id="a-func"></a>

<img src="assets/ui/section-de-2.svg" alt="WAS ES KANN" width="100%">

## ⚡ Was es kann

<table>
<tr><td width="50%"><img src="assets/ui/feature-de-1.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-de-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-de-3.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-de-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-de-5.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-de-6.svg" width="100%"></td></tr>
</table>

<a id="a-flujo"></a>

<img src="assets/ui/section-de-3.svg" alt="ABLAUF" width="100%">

## 🔁 Ablauf

<img src="assets/ui/pipeline-de.svg" alt="pipeline" width="100%">

<a id="a-arq"></a>

<img src="assets/ui/section-de-4.svg" alt="ARCHITEKTUR" width="100%">

## 🏗️ Architektur

Das native Fenster (Swift) öffnet die Oberfläche, die `cabra-beats-app.py` nur auf `127.0.0.1` mit einem Token pro Sitzung bereitstellt. Der Server koordiniert die lokalen Engines und hält die Bibliothek auf der Datenplatte.

```mermaid
flowchart LR
  W["🪟 Natives Fenster<br>Swift"] --> S["⚙️ cabra-beats-app.py<br>lokaler Server + Token"]
  S --> LY["✍️ Text<br>Ollama"]
  S --> MU["🎵 Musik<br>ACE-Step :8001"]
  S --> VO["🎤 Stimme<br>Gemini TTS · RVC"]
  S --> CO["🖼️ Cover<br>Pillow"]
  S --> VI["🎬 Musikvideo<br>FFmpeg"]
  S <--> LB[("📚 Bibliothek<br>Fingerabdrücke · Credits")]
  VI --> YT["📤 YouTube<br>Data API"]
```

> 🔒 Die YouTube-Geheimnisse (`client_secret.json`, `token.json`) liegen nur in `~/IslandCrewAI/youtube/` und sind **nicht** in diesem Repository. Uploads gehen als **privat** und mit deklariertem synthetischem Inhalt raus.

<div align="center"><img src="assets/video.webp" alt="CABRA BEATS" width="100%"></div>

<!-- crew:inicio -->

## 🐐 Die Crew

<p align="center"><i>Die Ziegen von Island Crew hinter der Bar</i></p>

<table>
<tr><td width="33%" align="center"><img src="assets/crew/cabra-curriculums.jpg" alt="Lebensläufe prüfen" width="100%"><br><sub><b>Lebensläufe prüfen</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-presenta.jpg" alt="Island Crew stellt sich vor" width="100%"><br><sub><b>Island Crew stellt sich vor</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-encargada.jpg" alt="Die Chefin des Lokals" width="100%"><br><sub><b>Die Chefin des Lokals</b></sub></td></tr>
</table>

<!-- crew:fin -->


<a id="a-tec"></a>

<img src="assets/ui/section-de-5.svg" alt="TECHNOLOGIE" width="100%">

## 🛠️ Technologie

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

<img src="assets/ui/section-de-6.svg" alt="STILE & SPRACHEN" width="100%">

## 🎚️ Stile & Sprachen

Basiskatalog (Stile lassen sich mischen):

`Afrobeat` · `Balada pop` · `Electrónica house` · `Flamenco pop` · `Hip hop boom bap` · `Hip hop drill` · `Hip hop melódico` · `Hip hop old school` · `Indie folk` · `Lo-fi hip hop` · `Pop tropical` · `Reggae` · `Reguetón` · `Rock` · `Trap`

Hauptsprachen: **Spanisch, Englisch, Italienisch und Deutsch**; Akzente aus Spanien, den Kanaren, Argentinien und mehr.

<img src="assets/ui/section-de-7.svg" alt="INSTALLIEREN & STARTEN" width="100%">

## 🚀 Installieren & starten

**Kostenloser Download** in der Island Crew Suite für Mac: **[island-crew-downloads](https://github.com/maximiliano-olmos-developer/island-crew-downloads)**.

Voraussetzungen: Mac mit Apple-Chip, 16 GB Arbeitsspeicher und rund 30 GB frei auf einer APFS-Platte für die Engines (von ihren offiziellen Seiten geladen).

Aus dem Quellcode: `bash scripts/app-nativa/construir.sh` baut das Symbol; `scripts/cabra-beats-lanzar.sh` öffnet es und `scripts/cabra-beats-parar.sh` beendet es.

<a id="a-lic"></a>

<img src="assets/ui/section-de-8.svg" alt="LIZENZ" width="100%">

## 📜 Lizenz

Originalwerk von [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/), erstellt mit Cabra Beats, Software von Island Crew Marketing. **Alle Rechte vorbehalten.** Um die Musik oder die Software zu nutzen, schreib an **hola@islandcrew.es**.

<img src="assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

<img src="scripts/cabra-recorte.png" width="200" alt="Cabra Beats">

Erstellt von **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** für Island Crew Marketing<br>
**hola@islandcrew.es** · <b>Made in den Kanaren 🌴</b>

</div>
