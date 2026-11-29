<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-00D9FF?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="assets/ui/hero-zh.svg" alt="CABRA BEATS" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-cabrasbeat&label=%F0%9F%91%81%20%E8%AE%BF%E9%97%AE%E9%87%8F&color=00d4ff&style=for-the-badge" alt="访问量"></p>
<!-- contador:fin -->

<img src="assets/logo.png" alt="Cabra Beats" width="180">

<a href="#a-que"><img src="assets/ui/nav-zh-que.svg" alt="简介" height="44"></a> <a href="#a-func"><img src="assets/ui/nav-zh-func.svg" alt="功能" height="44"></a> <a href="#a-flujo"><img src="assets/ui/nav-zh-flujo.svg" alt="流程" height="44"></a> <a href="#a-arq"><img src="assets/ui/nav-zh-arq.svg" alt="架构" height="44"></a> <a href="#a-tec"><img src="assets/ui/nav-zh-tec.svg" alt="技术栈" height="44"></a> <a href="#a-lic"><img src="assets/ui/nav-zh-lic.svg" alt="许可" height="44"></a>

<h3>为商家和任何项目打造的原创 AI 音乐：歌曲、封面、音乐视频与 YouTube，全部在你的 Mac 上完成。</h3>

<a href="https://github.com/maximiliano-olmos-developer/island-crew-downloads"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-Island%20Crew%20Suite%20%C2%B7%20Mac-FFB52E?style=for-the-badge&labelColor=07132D&logo=apple&logoColor=white" alt="download"></a>

<img src="assets/ui/ticker-zh.svg" alt="status" width="100%">
<img src="assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-que"></a>

<img src="assets/ui/section-zh-1.svg" alt="简介" width="100%">

## 🎧 简介

**Cabra Beats** 是 **Island Crew** 为商家（餐厅、酒吧、咖啡馆……）和各类项目打造的音乐创作软件。它是一款 Mac 桌面应用，带原生 Swift 窗口和本地 Python 服务器，能写歌词、做音乐、设计封面、制作音乐视频并上传到 YouTube。

> 它在你的 Mac 上运行，完全免费。声音克隆（RVC）**只能用于你自己的声音，或已获得授权的人的声音**。

<img src="assets/ui/stats-zh.svg" alt="stats" width="100%">

<a id="a-func"></a>

<img src="assets/ui/section-zh-2.svg" alt="功能" width="100%">

## ⚡ 功能

<table>
<tr><td width="50%"><img src="assets/ui/feature-zh-1.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-zh-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-zh-3.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-zh-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-zh-5.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-zh-6.svg" width="100%"></td></tr>
</table>

<a id="a-flujo"></a>

<img src="assets/ui/section-zh-3.svg" alt="流程" width="100%">

## 🔁 流程

<img src="assets/ui/pipeline-zh.svg" alt="pipeline" width="100%">

<a id="a-arq"></a>

<img src="assets/ui/section-zh-4.svg" alt="架构" width="100%">

## 🏗️ 架构

原生窗口（Swift）打开由 `cabra-beats-app.py` 提供的界面，仅监听 `127.0.0.1`，每次会话使用独立令牌。服务器协调本地引擎，并把曲库保存在数据盘上。

```mermaid
flowchart LR
  W["🪟 原生窗口<br>Swift"] --> S["⚙️ cabra-beats-app.py<br>本地服务器 + 令牌"]
  S --> LY["✍️ 歌词<br>Ollama"]
  S --> MU["🎵 音乐<br>ACE-Step :8001"]
  S --> VO["🎤 人声<br>Gemini TTS · RVC"]
  S --> CO["🖼️ 封面<br>Pillow"]
  S --> VI["🎬 音乐视频<br>FFmpeg"]
  S <--> LB[("📚 曲库<br>指纹 · 署名")]
  VI --> YT["📤 YouTube<br>Data API"]
```

> 🔒 YouTube 密钥（`client_secret.json`、`token.json`）只保存在 `~/IslandCrewAI/youtube/`，**不在**本仓库中。上传默认设为 **私密**，并声明为合成内容。

<div align="center"><img src="assets/video.webp" alt="CABRA BEATS" width="100%"></div>

<!-- crew:inicio -->

## 🐐 团队

<p align="center"><i>Island Crew 的山羊们，在吧台后</i></p>

<table>
<tr><td width="33%" align="center"><img src="assets/crew/cabra-curriculums.jpg" alt="审阅简历" width="100%"><br><sub><b>审阅简历</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-presenta.jpg" alt="Island Crew 向你介绍" width="100%"><br><sub><b>Island Crew 向你介绍</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-encargada.jpg" alt="店铺经理" width="100%"><br><sub><b>店铺经理</b></sub></td></tr>
</table>

<!-- crew:fin -->


<a id="a-tec"></a>

<img src="assets/ui/section-zh-5.svg" alt="技术栈" width="100%">

## 🛠️ 技术栈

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

<img src="assets/ui/section-zh-6.svg" alt="风格与语言" width="100%">

## 🎚️ 风格与语言

基础风格目录（风格可以混合）：

`Afrobeat` · `Balada pop` · `Electrónica house` · `Flamenco pop` · `Hip hop boom bap` · `Hip hop drill` · `Hip hop melódico` · `Hip hop old school` · `Indie folk` · `Lo-fi hip hop` · `Pop tropical` · `Reggae` · `Reguetón` · `Rock` · `Trap`

主要语言：**西班牙语、英语、意大利语和德语**；支持西班牙、加那利群岛、阿根廷等地口音。

<img src="assets/ui/section-zh-7.svg" alt="安装与运行" width="100%">

## 🚀 安装与运行

在 Mac 版 Island Crew Suite 中 **免费下载**：**[island-crew-downloads](https://github.com/maximiliano-olmos-developer/island-crew-downloads)**。

要求：搭载 Apple 芯片的 Mac、16 GB 内存，以及 APFS 磁盘上约 30 GB 可用空间用于引擎（从官方网站下载）。

从源码运行：`bash scripts/app-nativa/construir.sh` 生成图标；`scripts/cabra-beats-lanzar.sh` 打开，`scripts/cabra-beats-parar.sh` 停止。

<a id="a-lic"></a>

<img src="assets/ui/section-zh-8.svg" alt="许可" width="100%">

## 📜 许可

[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/) 的原创作品，使用 Island Crew Marketing 的软件 Cabra Beats 创作。**保留所有权利。** 如需使用音乐或软件，请联系 **hola@islandcrew.es**。

<img src="assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

<img src="scripts/cabra-recorte.png" width="200" alt="Cabra Beats">

由 **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** 为 Island Crew Marketing 创建<br>
**hola@islandcrew.es** · <b>产自加那利群岛 🌴</b>

</div>
