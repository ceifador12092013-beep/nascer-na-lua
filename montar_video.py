#!/usr/bin/env python3
"""Monta MP4 EN: frames PNG limpos (quadro inteiro 480x854, sem faixa
desfocada) + narracao final + legendas amarelas pequenas (2-4 palavras,
~86,5% da altura) sincronizadas por frase. Sem glitch."""
import os, subprocess, sys
BASE = os.path.expanduser("~/workspace/ps1-lowpoly/nascer-na-lua")
OUT = os.path.expanduser("~/workspace/your_files/nascer-na-lua-en-final-480p.mp4")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PHRASES = [(0.1, 1.69, 'What if you were born on the Moon?'), (2.31, 3.94, "Well, first you'd have to be there"), (4.56, 8.33, 'And check this out, you could jump two meters higher and land like nothing happened'), (8.95, 11.82, "Up there gravity is super weak, so you'd grow up light"), (12.44, 21.04, 'But your body gets used to it, and then your bones would get really weak, your muscles super small, and your heart working in lazy mode, because it never had to push hard for real'), (21.66, 28.59, 'Then, at eighteen, you come to Earth all confident, take one step and collapse, with your body weighing six times more than you were used to'), (29.21, 32.85, 'Standing up, for you, would be like lifting the whole world on your back'), (33.47, 35.86, "Hmm... he's doing well")]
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
