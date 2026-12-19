# Padrão visual das postagens do Mustache (definido pelo Léo em 19/12/2026)

Mesma identidade do site depois do redesign de 12/12.

- Fundo Noite `#0d0f10`, cartões Couro `#141718` com borda `#262b2c`; texto Talco `#eceFed`, apoio `#969e9b`.
- Destaque Hortelã `#34d399` só em parte do título (a segunda frase) e em detalhes; brilho verde suave embaixo (`.glow`).
- Títulos: Archivo estreita (`font-stretch: 66%`), peso 600, sem itálico, uma cor por trecho.
- Texto: Archivo normal. Rótulos e números pequenos (1/7, 01, rodapés): IBM Plex Mono, sem maiúsculas espaçadas.
- Logo: bigode na cor do texto + "mustache" na Archivo estreita, sem o ladrilho verde.
- Botão principal branco-gelo (`.btn`, fundo claro, texto escuro).
- Feed 1080×1350 (4:5), margens 92 px; stories 1080×1920, conteúdo centralizado longe das bordas de cima e de baixo.
- Textos sem exclamação. Reels sempre com som (batida + efeitos, `audio.py`) e gancho no primeiro quadro.

Arquivos: `base.css` (estilo), `slides.py` (exemplo de carrossel e stories), `render.js` (Playwright → JPEG), `reel/` (animação quadro a quadro + ffmpeg), `fonts/`.
Os caminhos dentro dos arquivos apontam para /home/user/work; ajuste ao copiar.
