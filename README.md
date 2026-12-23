# Nascer na Lua — pacote Buildkite v9 (loop noturno 2026-12-22/23)

- `nascer-na-lua.blend` — 749 frames, 480×854, 24 fps, texturas EMPACOTADAS
  (conferido isolado: 0 imagens externas, personagem/cientista com textura).
- `entrada/voz-v8.mp3` — narração 31,17s (montar_video usa este arquivo).
- `render_range.py` — mapa de cenas v8/v9 + esconder sets por visible_camera
  (hide_render animado dos domos vazava céu de outro set).
- `montar_video.py` — legendas v8 + glitch na transição pro cientista.
- `.buildkite/pipeline.yml` — TOTAL=749, fila linux-small, libs X11/GL.

## Para disparar (agente principal, pelo navegador)
1. Subir os arquivos pequenos no repo ceifador12092013-beep/nascer-na-lua
   (render_range.py, montar_video.py, entrada/voz-v8.mp3, pipeline.yml).
2. O .blend tem ~51 MB (acima do limite web de 25 MB): publicar como asset
   de uma Release nova (v2) e acrescentar no pipeline o download do asset
   antes do render, como foi feito na v1 — ou push via git.
3. Disparar a pipeline sss-1/nascer-na-lua e baixar o artefato
   nascer-na-lua-480p.mp4. Nada postado sem Daniel decidir.
