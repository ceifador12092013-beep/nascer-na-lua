# Nascer na Lua — pacote Buildkite v11 (2026-12-23)

- `nascer-na-lua.blend` — 747 frames, 480×854, 24 fps, texturas EMPACOTADAS
  (conferido isolado: 0 imagens externas, frames 1-747).
- `entrada/voz-v11.mp3` — narração 31,12s sincronizada com o gancho
  ("E se" tiro, "Bem..." no voo, chegada no "na Lua").
- `render_range.py` — mapa de cenas + esconder sets por visible_camera.
- `montar_video.py` — legendas v11 + glitch na transição pro cientista.
- `.buildkite/pipeline.yml` — TOTAL=747, fila linux-small, libs completas
  (incl. libxkbcommon0/libsm6), baixa o .blend do asset da Release v3.

## Para disparar (agente principal, pelo navegador)
1. Subir os arquivos pequenos no repo ceifador12092013-beep/nascer-na-lua
   (render_range.py, montar_video.py, entrada/voz-v11.mp3, .buildkite/pipeline.yml).
2. O .blend tem ~52 MB (acima do limite web de 25 MB): publicar como asset
   da Release v3 (o pipeline já baixa de releases/download/v3/).
3. Disparar a pipeline sss-1/nascer-na-lua e baixar o artefato
   nascer-na-lua-480p.mp4. Nada postado sem Daniel decidir.
