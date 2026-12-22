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
    (0.00, 1.31, "E se você nascesse na Lua?"),
    (1.65, 3.13, "Seu primeiro pulo já passava do teto"),
    (3.47, 7.74, "Lá a gravidade é bem fraquinha, então você cresceria leve,"),
    (7.99, 9.80, "levantando a geladeira com uma mão só e caindo devagarzinho, igual câmera lenta"),
    (10.19, 10.82, "E olha que doideira,"),
    (11.07, 14.48, "o primeiro pôr do sol da sua vida só ia chegar duas semanas depois de você nascer"),
    (14.89, 17.94, "Só que o corpo acostuma com aquilo, e aí seus ossos iam ficar fraquinhos,"),
    (18.19, 23.09, "seus músculos bem pequenos e seu coração trabalhando no modo preguiça, porque ele nunca precisou fazer força de verdade"),
    (23.47, 25.84, "Aí, com dezoito anos, você vem pra Terra todo confiante,"),
    (26.11, 27.30, "dá um passo e desaba,"),
    (27.57, 30.03, "com o corpo pesando seis vezes mais do que você estava acostumado"),
    (30.37, 31.29, "Ficar de pé, pra você,"),
    (31.55, 33.32, "ia ser tipo levantar o mundo inteiro nas costas"),
    (35.14, 37.60, "Hum... ele está indo bem"),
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

filters = ["hqdn3d=5:3:7:5"]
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
    "-i", f"{BASE}/entrada/voz.mp3",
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
