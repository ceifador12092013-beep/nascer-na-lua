# Disparo v18 PT depois EN (sequência, repo compartilhado)
Repo: https://github.com/ceifador12092013-beep/nascer-na-lua
Pipeline: https://buildkite.com/sss-1/nascer-na-lua
1. Criar Release v9 no repo e subir como asset: nascer-na-lua-v18.blend (do pacote PT, ~103 MB). Pipeline baixa de releases/download/v9/nascer-na-lua-v18.blend. NÃO subir o blend no repo (passa de 25 MB do upload web).
2. PT primeiro: subir ao repo os arquivos pequenos do pacote nascer-na-lua-buildkite-pt-v18 preservando pastas: .buildkite/pipeline.yml, montar_video.py, render_range.py, README.md, entrada/voz-final.mp3, entrada/efeitos/*.wav (6), intro/frame_0001.png..frame_0036.png (36). Commit dispara build; cancelar builds intermediários se travarem a concorrência. Esperar 8/8 trechos + montagem passarem e baixar o artefato nascer-na-lua-pt-v18-480p.mp4.
3. Depois EN: substituir no repo pelos arquivos pequenos do pacote nascer-na-lua-buildkite-en-v18 (mesmas pastas; voz/intro/montar/pipeline do EN). Novo commit dispara; cancelar intermediários; baixar nascer-na-lua-en-v18-480p.mp4.
4. Conferir os dois MP4 (480x854, 24fps, ~35,8s, áudio+efeitos, intro, legendas) e entregar. Nada postado.
