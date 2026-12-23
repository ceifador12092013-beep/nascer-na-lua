#!/usr/bin/env python3
"""Monta o MP4 final: frames PNG + voz.mp3 do Daniel + legendas amarelas
pequenas (2-4 palavras, ~87% da altura) sincronizadas pelos tempos reais
das frases medidos no MP3 (silencedetect). Denoise temporal leve."""
import os, subprocess, sys

BASE = os.getcwd()
OUT = os.path.join(os.getcwd(), "nascer-na-lua-480p.mp4")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# (inicio, fim, texto) - tempos reais medidos no voz.mp3
PHRASES = [
    (0.00, 1.65, "E se você nascesse na Lua?"),
    (1.93, 3.26, "Bem, primeiro você teria que estar lá"),
    (3.53, 7.75, "E olha que doideira, você ia poder pular dois metros a mais e cair como se nada tivesse acontecido"),
(8.17, 11.22, "Só que o corpo acostuma com aquilo, e aí seus ossos iam ficar fraquinhos,"),
(11.47, 16.37, "seus músculos bem pequenos e seu coração trabalhando no modo preguiça, porque ele nunca precisou fazer força de verdade"),
(16.75, 19.12, "Aí, com dezoito anos, você vem pra Terra todo confiante,"),
(19.39, 20.58, "dá um passo e desaba,"),
(20.85, 23.31, "com o corpo pesando seis vezes mais do que você estava acostumado"),
(23.65, 24.57, "Ficar de pé, pra você,"),
(24.83, 26.60, "ia ser tipo levantar o mundo inteiro nas costas"),
(28.42, 30.88, "Hum... ele está indo bem"),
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
           "rgbashift=rh=7:bh=-7:enable='between(t,27.83,28.53)'",
           "noise=alls=30:allf=t:enable='between(t,27.83,28.53)'",
           "eq=saturation=2.4:enable='between(t,27.83,28.53)'",
           "negate=enable='between(t,28.12,28.20)'"]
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
    "-i", f"{BASE}/entrada/voz-v8.mp3",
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
