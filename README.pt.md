<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-00D9FF?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="assets/ui/hero-pt.svg" alt="CABRA BEATS" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-cabrasbeat&label=%F0%9F%91%81%20VISITAS&color=00d4ff&style=for-the-badge" alt="VISITAS"></p>
<!-- contador:fin -->

<img src="assets/logo.png" alt="Cabra Beats" width="180">

<a href="#a-que"><img src="assets/ui/nav-pt-que.svg" alt="O QUE É" height="44"></a> <a href="#a-func"><img src="assets/ui/nav-pt-func.svg" alt="FUNÇÕES" height="44"></a> <a href="#a-flujo"><img src="assets/ui/nav-pt-flujo.svg" alt="FLUXO" height="44"></a> <a href="#a-arq"><img src="assets/ui/nav-pt-arq.svg" alt="ARQUITETURA" height="44"></a> <a href="#a-tec"><img src="assets/ui/nav-pt-tec.svg" alt="TECNOLOGIA" height="44"></a> <a href="#a-lic"><img src="assets/ui/nav-pt-lic.svg" alt="LICENÇA" height="44"></a>

<h3>Música original com IA para negócios e qualquer projeto: canção, capa, videoclipe e YouTube, tudo no teu Mac.</h3>

<a href="https://github.com/maximiliano-olmos-developer/island-crew-downloads"><img src="https://img.shields.io/badge/Descarregar-Island%20Crew%20Suite%20%C2%B7%20Mac-FFB52E?style=for-the-badge&labelColor=07132D&logo=apple&logoColor=white" alt="download"></a>

<img src="assets/ui/ticker-pt.svg" alt="status" width="100%">
<img src="assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-que"></a>

<img src="assets/ui/section-pt-1.svg" alt="O QUE É" width="100%">

## 🎧 O que é

**Cabra Beats** é o software de criação musical da **Island Crew** para negócios (restaurantes, bares, cafés…) e qualquer tipo de projeto. É uma app de secretária para Mac, com janela nativa em Swift e um servidor Python local, que escreve a letra, faz a música, desenha a capa, monta o videoclipe e o sobe para o YouTube.

> Funciona no teu Mac e não custa nada. A clonagem de voz (RVC) é **só para a tua própria voz ou de pessoas que te deram autorização**.

<img src="assets/ui/stats-pt.svg" alt="stats" width="100%">

<a id="a-func"></a>

<img src="assets/ui/section-pt-2.svg" alt="O QUE FAZ" width="100%">

## ⚡ O que faz

<table>
<tr><td width="50%"><img src="assets/ui/feature-pt-1.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-pt-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-pt-3.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-pt-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="assets/ui/feature-pt-5.svg" width="100%"></td><td width="50%"><img src="assets/ui/feature-pt-6.svg" width="100%"></td></tr>
</table>

<a id="a-flujo"></a>

<img src="assets/ui/section-pt-3.svg" alt="FLUXO" width="100%">

## 🔁 Fluxo

<img src="assets/ui/pipeline-pt.svg" alt="pipeline" width="100%">

<a id="a-arq"></a>

<img src="assets/ui/section-pt-4.svg" alt="ARQUITETURA" width="100%">

## 🏗️ Arquitetura

A janela nativa (Swift) abre a interface servida por `cabra-beats-app.py` apenas em `127.0.0.1`, com um token por sessão. O servidor coordena os motores locais e guarda a biblioteca no disco de dados.

```mermaid
flowchart LR
  W["🪟 Janela nativa<br>Swift"] --> S["⚙️ cabra-beats-app.py<br>servidor local + token"]
  S --> LY["✍️ Letra<br>Ollama"]
  S --> MU["🎵 Música<br>ACE-Step :8001"]
  S --> VO["🎤 Voz<br>Gemini TTS · RVC"]
  S --> CO["🖼️ Capa<br>Pillow"]
  S --> VI["🎬 Videoclipe<br>FFmpeg"]
  S <--> LB[("📚 Biblioteca<br>impressões digitais · créditos")]
  VI --> YT["📤 YouTube<br>Data API"]
```

> 🔒 Os segredos do YouTube (`client_secret.json`, `token.json`) vivem só em `~/IslandCrewAI/youtube/` e **não** estão neste repositório. As subidas saem como **privadas** e com conteúdo sintético declarado.

<div align="center"><img src="assets/video.webp" alt="CABRA BEATS" width="100%"></div>

<!-- crew:inicio -->

## 🐐 A Crew

<p align="center"><i>As cabras da Island Crew, ao balcão</i></p>

<table>
<tr><td width="33%" align="center"><img src="assets/crew/cabra-curriculums.jpg" alt="A rever currículos" width="100%"><br><sub><b>A rever currículos</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-presenta.jpg" alt="A Island Crew apresenta-se" width="100%"><br><sub><b>A Island Crew apresenta-se</b></sub></td><td width="33%" align="center"><img src="assets/crew/cabra-encargada.jpg" alt="A gerente do espaço" width="100%"><br><sub><b>A gerente do espaço</b></sub></td></tr>
</table>

<!-- crew:fin -->


<a id="a-tec"></a>

<img src="assets/ui/section-pt-5.svg" alt="TECNOLOGIA" width="100%">

## 🛠️ Tecnologia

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

<img src="assets/ui/section-pt-6.svg" alt="ESTILOS E IDIOMAS" width="100%">

## 🎚️ Estilos e idiomas

Catálogo base (os estilos podem misturar-se):

`Afrobeat` · `Balada pop` · `Electrónica house` · `Flamenco pop` · `Hip hop boom bap` · `Hip hop drill` · `Hip hop melódico` · `Hip hop old school` · `Indie folk` · `Lo-fi hip hop` · `Pop tropical` · `Reggae` · `Reguetón` · `Rock` · `Trap`

Idiomas principais: **espanhol, inglês, italiano e alemão**; sotaques de Espanha, das Canárias, da Argentina e mais.

<img src="assets/ui/section-pt-7.svg" alt="INSTALAR E USAR" width="100%">

## 🚀 Instalar e usar

**Download gratuito** dentro da Island Crew Suite para Mac: **[island-crew-downloads](https://github.com/maximiliano-olmos-developer/island-crew-downloads)**.

Requisitos: Mac com chip Apple, 16 GB de memória e cerca de 30 GB livres num disco APFS para os motores (descarregados dos sites oficiais).

A partir do código: `bash scripts/app-nativa/construir.sh` constrói o ícone; `scripts/cabra-beats-lanzar.sh` abre-o e `scripts/cabra-beats-parar.sh` para-o.

<a id="a-lic"></a>

<img src="assets/ui/section-pt-8.svg" alt="LICENÇA" width="100%">

## 📜 Licença

Obra original de [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/), criada com o Cabra Beats, software da Island Crew Marketing. **Todos os direitos reservados.** Para usar a música ou o software, escreve para **hola@islandcrew.es**.

<img src="assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

<img src="scripts/cabra-recorte.png" width="200" alt="Cabra Beats">

Criado por **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** para a Island Crew Marketing<br>
**hola@islandcrew.es** · <b>Feito nas Ilhas Canárias 🌴</b>

</div>
