#!/usr/bin/env python3
"""Monta MP4 v18 EN: frames 480x854 + narracao + intro v2 transparente
+ efeitos sonoros + legendas amarelas (1a frase inteira num bloco so)."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "nascer-na-lua-en-v18-480p.mp4")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INTRO_START = 4.82
PHRASES = [(0.1, 1.69, 'What if you were born on the Moon?'), (2.31, 3.94, "Well, first you'd have to be there"), (4.56, 8.33, 'And check this out, you could jump two meters higher and land like nothing happened'), (8.95, 11.82, "Up there gravity is super weak, so you'd grow up light"), (12.44, 21.04, 'But your body gets used to it, and then your bones would get really weak, your muscles super small, and your heart working in lazy mode, because it never had to push hard for real'), (21.66, 28.59, 'Then, at eighteen, you come to Earth all confident, take one step and collapse, with your body weighing six times more than you were used to'), (29.21, 32.85, 'Standing up, for you, would be like lifting the whole world on your back'), (33.47, 35.86, "Hmm... he's doing well")]
# (arquivo, tempo_s, volume)
EFFECTS = [("01-tiro-canhao.wav",0.65,0.50),("02-espatifada-lua.wav",5.05,0.60),
 ("03-pulo.wav",5.70,0.35),("03b-pulo-alienigena.wav",5.78,0.25),
 ("03-pulo.wav",7.50,0.35),("03b-pulo-alienigena.wav",7.58,0.25),
 ("03-pulo.wav",9.30,0.35),("03b-pulo-alienigena.wav",9.38,0.25),
 ("03-pulo.wav",11.10,0.35),("03b-pulo-alienigena.wav",11.18,0.25),
 ("04-desabamento.wav",25.90,0.60),("05-carimbo-cientista.wav",34.80,0.70)]
def chunks(text, n=3):
    words=text.split(); out=[]; i=0
    while i<len(words):
        take=n+1 if len(words)-i==n+1 else n
        out.append(" ".join(words[i:i+take]).lower().strip(",")); i+=take
    return out
filters=["hqdn3d=5:3:7:5"]
LEG=os.path.join(HERE,"legendas-montagem"); os.makedirs(LEG,exist_ok=True); n=0
for idx,(start,end,text) in enumerate(PHRASES):
    if idx==0:  # 1a frase inteira, sem picotar
        cs=[text.lower()]; size=24
    else:
        cs=chunks(text); size=27
    total=sum(len(c.split()) for c in cs); t=start
    for c in cs:
        dur=(end-start)*len(c.split())/total
        tf=os.path.join(LEG,f"leg-{n}.txt"); n+=1
        open(tf,"w").write(c)
        filters.append(f"drawtext=fontfile={FONT}:textfile={tf}:fontsize={size}:fontcolor=yellow:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h*0.865:enable='between(t\\,{t:.2f}\\,{t+dur:.2f})'")
        t+=dur
fc=",".join(filters)+f"[base];[2:v]format=rgba,setpts=PTS+{INTRO_START}/TB[intro];[base][intro]overlay=0:0:eof_action=pass[vout];"
fc+="[1:a]aresample=44100[voz];"
labels=["[voz]"]
for i,(fn,at,vol) in enumerate(EFFECTS):
    fc+=f"[{3+i}:a]aresample=44100,volume={vol},adelay={int(at*1000)}:all=1[fx{i}];"
    labels.append(f"[fx{i}]")
fc+="".join(labels)+f"amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]"
cmd=["ffmpeg","-y","-framerate","24","-i",os.path.join(HERE,"frames/frame_%04d.png"),
 "-i",os.path.join(HERE,"entrada/voz-final.mp3"),
 "-framerate","24","-i",os.path.join(HERE,"intro/frame_%04d.png")]
for fn,at,vol in EFFECTS:
    cmd+=["-i",os.path.join(HERE,"entrada/efeitos",fn)]
cmd+=["-filter_complex",fc,"-map","[vout]","-map","[aout]","-c:v","libx264",
 "-pix_fmt","yuv420p","-crf","19","-preset","medium","-r","24","-c:a","aac",
 "-b:a","160k","-shortest","-movflags","+faststart",OUT]
r=subprocess.run(cmd,capture_output=True,text=True)
print(r.stderr[-3000:])
if r.returncode!=0: sys.exit(r.returncode)
print("OK",OUT,os.path.getsize(OUT))
