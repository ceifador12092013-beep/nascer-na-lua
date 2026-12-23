#!/usr/bin/env python3
"""Monta MP4 v18 PT: frames 480x854 + narracao + intro v2 transparente
+ efeitos sonoros + legendas amarelas (1a frase inteira num bloco so)."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "nascer-na-lua-pt-v18-480p.mp4")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INTRO_START = 5.28
PHRASES = [(0.0, 1.74, 'E se você nascesse na Lua?'), (1.74, 3.95, 'Bem, primeiro você teria que estar lá'), (3.95, 10.59, 'E olha que doideira, você ia poder pular dois metros a mais e cair como se nada tivesse acontecido'), (10.59, 21.66, 'Só que o corpo acostuma com aquilo, e aí seus ossos iam ficar fraquinhos, seus músculos bem pequenos e seu coração trabalhando no modo preguiça, porque ele nunca precisou fazer força de verdade'), (21.66, 27.99, 'Aí, com dezoito anos, você vem pra Terra todo confiante, dá um passo e desaba, com o corpo pesando seis vezes mais do que você estava acostumado'), (27.99, 31.62, 'Ficar de pé, pra você, ia ser tipo levantar o mundo inteiro nas costas'), (33.1, 35.8, 'Hum... ele está indo bem')]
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
