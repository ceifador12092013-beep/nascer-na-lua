#!/usr/bin/env python3
"""Monta o MP4 final: frames PNG + voz.mp3 do Daniel + legendas amarelas
pequenas (2-4 palavras, ~87% da altura) sincronizadas pelos tempos reais
das frases medidos no MP3 (silencedetect). Denoise temporal leve."""
import os, subprocess, sys

BASE = os.path.expanduser("~/workspace/ps1-lowpoly/nascer-na-lua")
OUT = os.path.expanduser("~/workspace/your_files/nascer-na-lua-480p.mp4")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# (inicio, fim, texto) - tempos reais medidos no voz.mp3
PHRASES = [
    (0.00, 0.50, "E se..."),
    (0.53, 1.84, "Bem, primeiro você teria que estar lá"),
    (1.87, 3.03, "você nascesse na Lua?"),
    (3.48, 7.70, "E olha que doideira, você ia poder pular dois metros a mais e cair como se nada tivesse acontecido"),
(8.12, 11.17, "Só que o corpo acostuma com aquilo, e aí seus ossos iam ficar fraquinhos,"),
(11.42, 16.32, "seus músculos bem pequenos e seu coração trabalhando no modo preguiça, porque ele nunca precisou fazer força de verdade"),
(16.70, 19.07, "Aí, com dezoito anos, você vem pra Terra todo confiante,"),
(19.34, 20.53, "dá um passo e desaba,"),
(20.80, 23.26, "com o corpo pesando seis vezes mais do que você estava acostumado"),
(23.60, 24.52, "Ficar de pé, pra você,"),
(24.78, 26.55, "ia ser tipo levantar o mundo inteiro nas costas"),
(28.37, 30.83, "Hum... ele está indo bem"),
]

def chunks(text, n=3):
    words = text.split()
    out, i = [], 0
    while i < len(words):
        take = n
        if len(words) - i == n + 1:
            take = n + 1
        out.append(" ".join(words[i:i + take]).lower().strip(","))
        i += take
    return out

filters = ["hqdn3d=5:3:7:5",
           # glitch na transicao pro cientista (Daniel, 2026-12-22)
           "rgbashift=rh=7:bh=-7:enable='between(t,27.78,28.48)'",
           "noise=alls=30:allf=t:enable='between(t,27.78,28.48)'",
           "eq=saturation=2.4:enable='between(t,27.78,28.48)'",
           "negate=enable='between(t,28.07,28.15)'"]
for start, end, text in PHRASES:
    cs = chunks(text)
    total_words = sum(len(c.split()) for c in cs)
    t = start
    for c in cs:
        dur = (end - start) * len(c.split()) / total_words
        esc = c.replace("\\", "\\\\").replace("'", "\\'").replace(":", "\\:")
        filters.append(
            f"drawtext=fontfile={FONT}:text='{esc}':fontsize=27:"
            f"fontcolor=yellow:borderw=3:bordercolor=black:"
            f"x=(w-text_w)/2:y=h*0.865:enable='between(t,{t:.2f},{t + dur:.2f})'")
        t += dur

cmd = [
    "ffmpeg", "-y",
    "-framerate", "24", "-i", f"{BASE}/frames/frame_%04d.png",
    "-i", f"{BASE}/entrada/voz-v11.mp3",
    "-vf", ",".join(filters),
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-preset", "medium",
    "-r", "24",
    "-c:a", "aac", "-b:a", "160k",
    "-shortest", "-movflags", "+faststart",
    OUT,
]
print(" ".join(cmd[:6]), "...")
r = subprocess.run(cmd, capture_output=True, text=True)
print(r.stderr[-2000:])
if r.returncode != 0:
    sys.exit(r.returncode)
print("OK", OUT, os.path.getsize(OUT))
