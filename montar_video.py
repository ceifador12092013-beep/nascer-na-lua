#!/usr/bin/env python3
"""Monta MP4 PT: frames PNG limpos (quadro inteiro 480x854, sem faixa
desfocada) + narracao final + legendas amarelas pequenas (2-4 palavras,
~86,5% da altura) sincronizadas por frase. Sem glitch."""
import os, subprocess, sys
BASE = os.path.expanduser("~/workspace/ps1-lowpoly/nascer-na-lua")
OUT = os.path.expanduser("~/workspace/your_files/nascer-na-lua-pt-final-480p.mp4")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PHRASES = [(0.0, 1.74, 'E se você nascesse na Lua?'), (1.74, 3.95, 'Bem, primeiro você teria que estar lá'), (3.95, 10.59, 'E olha que doideira, você ia poder pular dois metros a mais e cair como se nada tivesse acontecido'), (10.59, 21.66, 'Só que o corpo acostuma com aquilo, e aí seus ossos iam ficar fraquinhos, seus músculos bem pequenos e seu coração trabalhando no modo preguiça, porque ele nunca precisou fazer força de verdade'), (21.66, 27.99, 'Aí, com dezoito anos, você vem pra Terra todo confiante, dá um passo e desaba, com o corpo pesando seis vezes mais do que você estava acostumado'), (27.99, 31.62, 'Ficar de pé, pra você, ia ser tipo levantar o mundo inteiro nas costas'), (33.1, 35.8, 'Hum... ele está indo bem')]
def chunks(text, n=3):
    words = text.split(); out, i = [], 0
    while i < len(words):
        take = n + 1 if len(words) - i == n + 1 else n
        out.append(" ".join(words[i:i + take]).lower().strip(","))
        i += take
    return out
filters = ["hqdn3d=5:3:7:5"]
# textfile evita quebra do drawtext com apostrofo (you'd/he's)
LEG = os.path.join(BASE, "legendas-montagem")
os.makedirs(LEG, exist_ok=True)
n = 0
for start, end, text in PHRASES:
    cs = chunks(text); total_words = sum(len(c.split()) for c in cs); t = start
    for c in cs:
        dur = (end - start) * len(c.split()) / total_words
        tf = os.path.join(LEG, f"leg-{n}.txt"); n += 1
        with open(tf, "w") as fh: fh.write(c)
        filters.append(f"drawtext=fontfile={FONT}:textfile={tf}:fontsize=27:fontcolor=yellow:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.865:enable='between(t\\,{t:.2f}\\,{t + dur:.2f})'")
        t += dur
cmd = ["ffmpeg","-y","-framerate","24","-i",f"{BASE}/frames/frame_%04d.png","-i",f"{BASE}/entrada/voz-final.mp3","-vf",",".join(filters),"-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium","-r","24","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT]
r = subprocess.run(cmd, capture_output=True, text=True)
print(r.stderr[-2000:])
if r.returncode != 0: sys.exit(r.returncode)
print("OK", OUT, os.path.getsize(OUT))
