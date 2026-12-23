# E se você nascesse na Lua? — Short low poly PS1

Vídeo vertical 480×854 (9:16), 24 fps, 909 frames, duração igual ao
`voz.mp3` enviado pelo Daniel (37,847 s). Nada postado.

## Entrada (só os dois arquivos do Daniel)
- `entrada/voz.mp3` — narração completa, usada como está, sem regravar.
- `entrada/roteiro-lua-final-37s-2026-12-22.md` — roteiro, fonte da verdade.

## Tempos reais das frases no MP3
Medidos com `ffmpeg silencedetect=noise=-35dB:d=0.25` no voz.mp3.
Os cortes de cena seguem esses tempos, não os arredondados do roteiro:

| Tempo no MP3 | Fala | Cena |
|---|---|---|
| 0,00–1,31 | "E se você nascesse na Lua?" | berço na base lunar |
| 1,65–3,13 | "Seu primeiro pulo já passava do teto" | bebê pulando pelo teto, Terra na janela |
| 3,47–9,80 | gravidade fraquinha / cresceria leve / geladeira / câmera lenta | crescendo flutuando, geladeira com uma mão, Coca descendo flutuando |
| 10,19–14,48 | primeiro pôr do sol duas semanas depois | calendário dia 1–14 folheando, reloginho girando, bebê dormindo/acordando, sol só descendo no dia 14 |
| 14,89–23,09 | corpo acostuma, ossos, músculos, coração preguiça | raio X: ossos afinando, músculos murchando, coração batendo devagar |
| 23,47–30,03 | dezoito anos, Terra, passo e desaba | foguete pousando, sai acenando, passo em câmera lenta, desaba de cara com poeira |
| 30,37–33,32 | levantar o mundo inteiro nas costas | tenta levantar tremendo segurando a cadeira, cai sentado |
| 33,32–35,14 | silêncio | sentado, cabeça baixa |
| 35,14–37,85 | "Hum... ele está indo bem" | cientista no laboratório escrevendo na prancheta |

## Como foi feito
- `build_lua.py` — constrói tudo no Blender (headless, Cycles CPU):
  cenários/props modelados por código (berço, base lunar, cozinha,
  geladeira, lata, calendário, relógio, painel de raio X com esqueleto/
  músculos/coração, foguete, cadeira, laboratório, prancheta), animação
  procedural por mira de ossos em espaço de mundo (IK analítico, joelho
  pra frente, cotovelo pra trás/baixo), expressões exageradas aprovadas
  pelo Daniel, tremulo leve de vértice PS1 em degraus de 2 frames, sem
  chiado sobre a imagem. Bebê = psx man em escala menor.
  - `-- test`: renderiza 17 frames de conferência (portão de qualidade).
  - `-- build`: anima os 909 frames e salva `nascer-na-lua.blend`.
- `render_range.py` — renderiza um trecho de frames do .blend escondendo
  os outros cenários (4 processos em paralelo).
- `montar_video.py` — junta frames + voz.mp3, denoise temporal leve e
  legendas amarelas pequenas minúsculas (2–4 palavras, ~86,5% da altura)
  sincronizadas pelos tempos medidos acima.
- `teste_cientista.py` — pose do cientista escrevendo (deltas + IK),
  conferida visualmente antes de entrar no vídeo.

## Créditos (licenças)
- Protagonista: **"psx man" by petya-petyavich**, CC Attribution —
  https://sketchfab.com/3d-models/psx-man-41b0580d4d5c4cc183cfeae523ea0a09
  (crédito obrigatório na descrição se publicar).
- Cientista: **Half-Life 1 Scientist by Mr. Snark**, CC Attribution —
  https://sketchfab.com/3d-models/half-life-1-scientist-64bc8b22c8ac4b2e9c72018257bf2449
  (personagem de Half-Life/Valve; a licença do upload não elimina os
  direitos da Valve — ressalva registrada).
- Cenários, props, cadeira, prancheta e animações: modelados por código
  neste projeto.

## Limites honestos
- Conferência por frames de teste olhados cena a cena, não assistindo ao
  movimento contínuo.
- Render Cycles com 3 samples + denoise temporal: pode restar grãozinho
  discreto, principalmente nas sombras.
- Bebê é o psx man em escala menor (mesma identidade/barba), não um bebê
  modelado à parte.
- Mão do cientista é o punho fechado do modelo: a caneta atravessa o
  punho e lê como pegada em 480p, sem dedos individuais.

## Refação (correções do Daniel, 2026-12-22)
- Bug do personagem sumido/escuridão corrigido: malha do psx man era
  selecionada errada (pegava um chão), texturas geradas não eram
  empacotadas no .blend e o render por trecho não desescondia o cenário
  atual. Conferido pelo caminho real de render antes do render final.
- Terra virou floresta bonitinha: pinheiros/rochas da biblioteca PS1,
  arbustos, tufos de grama em plano com textura alpha desenhada, flores,
  caminho de terra e chão com textura de grama desenhada/pixelada
  (lâminas, sombra e terra) que engana o olho — nada de quadrado chapado.
- Casa na Lua mobiliada com a biblioteca PS1 já baixada (TV de tubo,
  ursinho no berço, poltrona xadrez, cadeira de madeira, caixa de cereal,
  plantas), deixando mais natural.
- Foguete remodelado com textura de metal desenhada: painéis, juntas,
  rebites, ferrugem escorrida, faixa vermelha gasta, fuligem na base,
  aro de janela, bocal, antena.
- Tudo PS1: textura desenhada fazendo o 3D onde o plano basta — paredes
  de pedra rochosa desenhada (relevo falso luz/sombra, frestas), chão de
  regolito com crateras/pedrinhas, madeira com veios, folhas, lousa.
- Raio X de verdade: personagem transparente (alpha animado só nessa
  cena), esqueleto/órgãos/músculos/coração DENTRO do corpo, e cubo de
  grade cartesiana azul tecnológica (shader transparente, linhas ciano)
  envolvendo a cena.
- Fundo girando: anel de nuvens roxas/azuis/rosas bizarras em volta de
  cada cenário, rotação lenta contínua (visível no céu, pela grade do
  raio X e acima das paredes).
- Laboratório: cápsula ao lado do cientista com energia roxa borbulhante
  (vidro translúcido, fumaça roxa girando/pulsando e 16 bolhas subindo);
  prancheta virada PRA ELE (papel pro cientista, costas pra câmera,
  caneta com contato andando nas linhas); quadro virou lousa de verdade
  com moldura de madeira, bandeja com giz/apagador, textura de giz com
  borrões, "E = mc2" mantido e rabiscos de giz (contas, seta, círculo)
  no lugar do "LUA -> TERRA".

## Modelos da biblioteca PS1 usados (licenças)
Biblioteca em `~/workspace/ps1-lowpoly/biblioteca-modelos/` (baixada em
2026-12-20 com autorização do Daniel, só pacotes gratuitos):
- Free PSX Starter Pack (Lowbit Lab), **CC0**: pinheiro grande, TV de
  tubo, ursinho, caixa de cereal.
- PSX Free Sampler (Fanix Studio), grátis p/ vídeos comerciais sem
  crédito, sem redistribuir os assets: pinheiro médio, rochas, cadeira
  de madeira, planta.
- PSX Starter Free (hopefulsham), uso comercial sem crédito, sem
  redistribuir os assets: poltrona xadrez.
Por isso o zip do projeto NÃO inclui os arquivos da biblioteca; o
`build_lua.py` importa deles pelo caminho local.

## Correções ditadas (2026-12-22, noite) + render final
- Raio X completo: dedos das mãos/pés, músculos do corpo todo, todos os
  órgãos dentro do personagem transparente (menos o pênis), cubo de grade
  cartesiana azul.
- Floresta com grama/folhas desenhadas e matinhos mais reais; poeira da
  queda maior e some rapidinho; nuvens brancas em shader de céu girando
  (sem modelar nuvem, nada de rosa); Coca da biblioteca (CC0).
- Calendário sem relógio, folha com malha dobrando, cena mais rápida.
- Pulo sem buraco: sobe devagar até quase bater no teto, balança a
  lâmpada, desce flutuando rindo, cabeça inteira no quadro.
- Lua extensa com crateras, casa domo iglu de pedra, móveis dentro e ao
  redor; tapete roxo fora da cena inicial (só interior da casa).
- Geladeira com textura nova e animação de pegar/levantar com peso:
  agacha e pega, inclinação progressiva, levanta com tremida, mão em
  contato no canto inferior.
- Cena da cadeira: fundo de fumaça roxa bizarra se mexendo (shader
  animado + nuvens de fumaça girando), roxa, não rosa.
- Béquer modelado com textura (vidro, graduações, líquido rosa, bolhas,
  bico e aro). Textura desenhada em tudo: Sol (granulação/manchas),
  Terra (continentes/nuvens/calotas), órgãos (veias/fibras), olhos
  (íris/pupila), ossos, músculos, tecidos, papel, metal escovado.
- Conferência frame a frame (14 frames do caminho real de render)
  olhada antes do render final 909/909 em 480×854.

## Mosaico v6 aprovado + ajuste do raio X (2026-12-22 19:20–19:22)
- Daniel aprovou o mosaico v6 e mandou renderizar; antes, ajuste no
  raio X: músculos deitados na diagonal, na reta/direção dos ossos
  (eixo longo alinhado a cada osso, sincronizados), osso de bacia
  atrás da bunda removido (coluna encurtada, sem descer atrás),
  ossos dos dedos das mãos (3 falanges + articulação) e dos pés
  maiores e bem visíveis.
- Fundo da cadeira: shader completo de nuvens roxas com textura
  estranha e partes escuras (não listras), girando rápido, sem
  objeto 3D. Foguete descendo/aterrissando com fogo e fumaça em
  sprites PNG planos pixelados estilo PS1, entrando e sumindo.
- Começo refeito: berço → pula do berço → cresce na frente dele →
  pega a geladeira e segue.
- Render final 909/909, 480×854, 24 fps, montado com a narração do
  Daniel (`entrada/voz.mp3`). Nada postado.
- Créditos se publicar: "psx man" by petya-petyavich (CC Attribution)
  e Half-Life 1 Scientist by Mr. Snark (CC Attribution), com a
  ressalva de direitos da Valve sobre o cientista.

## Revisão v7 (Daniel, 2026-12-22 20:19–20:23) — mosaico p/ aprovação
- Gancho novo: canhão na Terra (céu normal) atira ele no "Bem,
  primeiro você teria que estar lá" (tiro ~1,95s), câmera acompanha
  o voo esperneando desesperado, céu vira espaço, espatifa na Lua
  ~3,12s, levanta a cabeça e sorri. Fala "primeiro pulo já passava
  do teto" REMOVIDA; abertura nova gerada em voz parecida e montada
  em `entrada/voz-v7.mp3` (duração total igual, 37,87s).
- Câmera no rosto deitado no berço, afasta, pula pra fora já no
  tamanho normal (sem crescer), pouso firme. Pulinhos até a
  geladeira (sem deslizar); levanta com UM braço, outra mão
  apoiada na cintura, expressão confiante.
- Pôr do sol/calendário fora. Trecho novo: "pular dois metros a
  mais e cair como se nada tivesse acontecido" (frase verídica:
  pulo de 40–50cm na Terra vira 2,4–3,0m na Lua), cena dele
  pulando estilo Mario na superfície, régua listrada de 2m ao
  lado, queda lenta e pouso firme com poeira.
- Glitch na transição pro cientista (34,55–35,25s no
  montar_video.py: RGB shift, ruído, saturação, flash negativo).
- Raio X: ossos dos dedos menores, alinhados com mãos/pés normais
  e encolhendo junto (comprimento também) no afinamento.
- Entrega desta rodada: só mosaico v7
  (`~/workspace/your_files/nascer-na-lua-mosaico-v7.png`), vídeo
  inteiro NÃO renderizado; render final só no Buildkite após
  aprovação. Limite: trechos novos de voz são TTS parecido, não a
  voz original; conferência por frames parados.

## Revisão v8 (Daniel, 2026-12-22 20:34) — mosaico p/ aprovação
- Ossos dos dedos REMOVIDOS do raio X (não estava modelando certo);
  esqueleto/músculos na diagonal/órgãos mantidos, sem osso atrás da bunda.
- CORTADOS do vídeo e da narração: sair/pular do berço e levantar a
  geladeira. Áudio novo `entrada/voz-v8.mp3` = voz-v7 sem o trecho
  3,47–10,19s; duração nova **31,17s** (748 frames). Fluxo: gancho
  canhão -> pulos Mario/dois metros -> raio X -> Terra/foguete/desaba
  -> cadeira fundo roxo -> glitch -> cientista. Legendas/glitch do
  montar_video.py deslocados -6,72s.
- Canhão agora numa VILA no alto de uma MONTANHA: cone de pedra com
  textura, platô, 4 casinhas (parede de pedra/madeira, telhado,
  janela acesa, chaminé), pinheiros, cerca e pedras, tudo PS1.
- Ele ENCOLHIDO dentro da boca do canhão, segurando a borda, antes
  do tiro. Tiro na DIAGONAL (sobe inclinado pra direita), câmera
  acompanhando na diagonal, céu normal virando espaço.
- Terra removida do fundo do primeiro frame. Lua de chegada só com
  terra lunar e crateras, separada da grama (sem briga de chão).
- Entrega: só mosaico v8; render final só no Buildkite após
  aprovação. Limite: trechos TTS da v7 continuam (abertura e pulo);
  conferência por frames parados, movimento só no vídeo.

## v10 (2026-12-23, mosaico para aprovacao, sem renderizar o inteiro)
- Pulos na Lua: camera acompanha o pulo (sobe/desce com ele, sempre
  enquadrado), poeira lunar no impulso e no pouso, animacao do pulo
  com impulso esticado, pernas ciclando e squash no pouso.
- Canhao: corpo girado na diagonal do cano (tilt 0.92 rad) dentro do
  canhao e na saida do tiro, endireitando no voo. Gancho retimiado
  para retencao: tiro aos 0.50s (no "E se..."), chegada/espatifada
  aos 1.50s (no "voce nascesse na Lua"), levanta e acena ate 3.47s.
  Audio NAO foi mexido (voz-v8 igual); "Bem, primeiro voce teria que
  estar la" toca com ele ja na Lua levantando.
- Raio X: ossos dos dedos sincronizados quadro a quadro com a mao/pe
  reais do rig (sync_fingers a partir do osso da mao), dentro dos
  dedos, encolhendo junto. Antes ficavam ~15cm abaixo da mao.
- Foguete: porta abre na dobradica (25.55-25.95s linha antiga), ele
  aparece na porta, pula pra fora, acena e desaba rapido
  (27.05-28.05s), poeira na queda.

## v11 (2026-12-23, Daniel aprovou renderizar apos corrigir)
- Audio sincronizado com o gancho: `entrada/voz-v11.mp3` (31,12s,
  747 frames) reordenado da voz-v8: "E se..." (0-0,50s, tiro aos
  0,40s) -> "Bem, primeiro voce teria que estar la" (0,53-1,84s,
  durante o voo) -> "voce nascesse na Lua?" (1,87-3,03s, chegada/
  espatifada aos 2,95s no "na Lua") -> resto igual (-0,05s).
  Trechos de abertura continuam TTS em voz parecida, emenda pode
  ser percebida. Legendas/glitch do montar_video.py atualizados.
- Voo mais longo (0,40-2,95s) esperneando, ceu virando espaco,
  poeira na chegada, levanta a cabeca sorrindo ate o corte (3,47s);
  aceno de filler removido.
- Personagem um pouco mais pra cima dentro do canhao (origin
  ox-0,52/z1,30, era ox-0,62/z1,16), encolhido na diagonal sem
  atravessar o cano pra baixo. Conferido em frame 0,25s (rodada
  anterior mais alta ficou fora do cano e foi revertida).
- Pacote Buildkite atualizado: blend 747 frames texturas
  empacotadas (0 externas, conferido isolado), voz-v11, pipeline
  TOTAL=747 com download do asset da Release v3 e libs completas.
  Render final so no Buildkite, nada postado.

## v12 (2026-12-23, correcao do canhao pedida pelo Daniel)
- Daniel viu no mosaico v11 que ele ainda atravessava o canhao pra
  baixo. Personagem recuado ao longo do eixo do cano e mais pra cima
  (origin ox-0,80/z1,24, escala 0,88), encolhido na diagonal, pes
  recolhidos pra dentro, braco na borda da boca: cabeca/tronco/braco
  pra fora da boca, pernas dentro, nenhuma parte atravessando a
  parede inferior. Conferido em close (0,10s/0,25s/0,45s) apos 4
  rodadas (fundo demais sumia; intermediario vazava mao/perna).
- Audio v11 sincronizado mantido (31,12s, 747 frames), resto igual.
- Mosaico v12 + mosaico so dos 3 primeiros frames do gancho para
  aprovacao do Daniel antes de renderizar. Pacote Buildkite com
  blend novo (747 frames, texturas empacotadas), voz-v11, pipeline
  TOTAL=747 / Release v3. Nada postado, render so apos aprovacao.

## v13 (2026-12-23, foguete + narracao normal 1x, mosaico p/ aprovacao)
- Foguete: ele DESCE AGACHADO JUNTO dentro do foguete (rosto e maos
  na vigia de vidro da portinhola, tremor da descida), nao mais
  agachado no chao esperando. BURACO de verdade na portinhola
  (boolean no corpo e na casca) + INTERIOR PS1 texturizado: parede
  de paineis/rebites, piso, anel de luz no teto, painel com botoes
  coloridos e tela, canos vermelhos, luz quente interna e faixa de
  luz sobre a abertura. Porta abre na dobradica apos o pouso, ele se
  esgueira pela abertura com ombro girado e maos no batente, pe no
  degrau com contato, peso transferindo, pisa no chao, acena e
  desaba rapido como aprovado. Fogo/poeira do pouso encurtados pra
  nao cobrir a saida; camera acompanha a saida.
- Narracao NORMAL sem cortes e em 1x (Daniel: estava estranha/
  cortada e acelerada): `entrada/voz-v13.mp3` (35,85s, 861 frames)
  = abertura TTS crua 1x ("E se voce nascesse na Lua? Bem, primeiro
  voce teria que estar la", 0-5,24s) + trecho do pulo TTS cru 1x
  (5,72-12,37s) + voz original do Daniel de 14,89s em diante
  (corpo/Terra/cadeira/cientista), pausas naturais entre frases.
  Desfeita a reordenacao da v11 e a aceleracao ~1,5x dos trechos.
  Trechos TTS continuam voz parecida, emenda pode ser percebida.
- Tempos novos (audio): tiro 0,65s durante "E se voce nascesse na
  Lua?", voo esperneando durante a fala toda, chegada/espatifada
  5,05s no "estar la", levanta sorrindo ate 5,66s; pulos Mario
  5,66-12,89s (animacao esticada a duracao real, queda lenta);
  raio X 12,89-21,47s; foguete desce 21,47-23,55s, porta abre
  23,62-24,02s, esgueira 24,02-24,42s, pisa no chao 24,62s, acena
  ate 25,05s, desaba 25,05-26,05s; cadeira 28,37-33,14s; glitch
  32,83-33,53s; cientista 33,14s+. Legendas/glitch/render_range
  atualizados; pipeline TOTAL=861.
- Entrega: mosaico da sequencia do foguete
  (your_files/nascer-na-lua-foguete-frames.png) para aprovacao,
  pacote Buildkite pronto (blend 861 frames, 0 texturas externas),
  render final so no Buildkite apos aprovacao. Nada postado.
  Limite: conferencia por frames parados; interior aparece melhor
  com a porta aberta e ele saindo (painel atras dele fica parcial).

## v13 sem glitch (2026-12-23, pedido do Daniel apos aprovar o mosaico)
- Removido o efeito de glitch da transicao pro cientista
  (rgbashift/noise/saturacao/negate 32,83-33,53s) do
  montar_video.py: corte limpo da cadeira/fundo roxo pro
  laboratorio. Backup montar_video_v13.py.bak. Resto da v13 igual
  (861 frames, voz-v13 normal 1x, foguete/interior aprovados).
- Pipeline TOTAL=861 apontando pro asset da Release v4 do blend
  v13 (antes v3/v12), com symlinks pros caminhos fixos dos scripts
  (frames/entrada/saida) como no build que passou. Pacote pronto
  pra renderizar no Buildkite; nada postado.

## v14 (2026-12-23, mosaico p/ aprovacao, sem renderizar)
- Narracao: emenda TTS->voz do Daniel na parte do esqueleto suavizada.
  Medido: TTS ~4,8 LU mais alto e bem mais brilhante (centroide ~515 Hz)
  que a voz dele (~345 Hz). Novo `entrada/voz-v14.mp3` (35,85s, mesma
  duracao/ordem, 1x, sem picotar): EQ de encontro nos dois lados (TTS
  escurecido, voz dele com presenca leve), volumes casados (-19,3 LUFS
  dos dois lados) e crossfade de 0,3s na pausa da emenda (12,45-12,75s).
  Limite: continua sendo TTS em voz parecida na abertura/pulo; o timbre
  aproxima, nao vira a voz dele.
- Gancho PROCEDURAL sem teletransporte: a trajetoria nasce dentro do
  canhao (mesma origem/escala/pose do encolhido aprovado), sai pela boca
  na diagonal com flash de fogo, fumaca e rastro atras dele,
  desacelerando no ar; pose encolhida vira esperneio aos poucos, escala
  e camera acompanham sem salto, e a queda termina em espatifada
  continua. Reacao natural antes do tiro: olha em volta, percebe,
  engole seco, treme e encolhe (chocado -> assustado).
- Raio X: fora o plano cartesiano/cubo azul; atras do esqueleto vai o
  fundo roxo de shader girando da cena da cadeira (mesmo material/domo),
  chao roxo escuro.
- Resto aprovado mantido (canhao sem atravessar, pulos camera/poeira,
  dedos sincronizados, foguete buraco/interior/porta/desaba, sem
  glitch, cientista). Backups build_lua_v13.py.bak e
  montar_video_v13semglitch.py.bak. Pipeline TOTAL=861 apontando pro
  asset da Release v5 do blend v14. Nada postado; render so Buildkite
  apos aprovacao do mosaico v14.

## v15 (2026-12-23, mosaico p/ aprovacao, sem renderizar)
- Raio X: fora o plano/chao roxo embaixo dele (Daniel) - mantido so o
  fundo roxo de shader girando (FundoRoxoRaioX) atras/embaixo, ele
  fica FLUTUANDO mesmo, sem nada pra pisar. Conferido em frames
  13,60/16,50/19,50/20,80s: fundo roxo continuo embaixo dos pes.
- Pulos na Lua mantidos (camera acompanhando + poeira, frames
  6,90/9,10/11,50s no mosaico v15) e todo o resto aprovado da v14
  (gancho procedural, narracao voz-v14, dedos sincronizados,
  foguete buraco/interior/porta/desaba, sem glitch, cientista).
- Backup build_lua_v14.py.bak. Pipeline TOTAL=861 apontando pro
  asset da Release v6 do blend v15. Nada postado; render so
  Buildkite apos aprovacao do mosaico v15.

## v16 (2026-12-23, mosaico p/ aprovacao, sem renderizar)
- Camera do gancho DE TRAS e EMBAIXO do canhao (Daniel): vista de
  tras do canhao com vila/montanha ao fundo, tiro procedural continuo
  e camera acompanhando atras dele no voo/queda ate espatifar na Lua
  com poeira; arco continuo pro sorriso/levantada. 4 rodadas de
  enquadramento (personagem sumia atras do cano / vila fora).
- Alienigenas com o modelo rigado enviado por Daniel
  (Modelo_do_alien_gena_rigado___0_swik.glb, reskin do psx man, rig
  mixamorig; tails dos ossos com comprimento absurdo no GLB, rest_len
  calculado das juntas): um atras andando (4,05-5,66s), outro do lado
  ajudando ele a levantar bem rapidinho apos espatifar (entra andando,
  mao nas costas, ele cai -> de pe ate 5,66s), depois pulos seguem.
- Resto aprovado mantido (pulos, raio X flutuando fundo roxo, dedos,
  foguete, sem glitch, cientista, voz-v14 1x). Backup
  build_lua_v15.py.bak. Pipeline TOTAL=861 apontando pro asset da
  Release v7 do blend v16. Nada postado; render so Buildkite apos
  aprovacao do mosaico v16.

## v17 (2026-12-23, correcao do Daniel apos o mosaico v16; render autorizado)
- Camera do canhao/gancho DE VOLTA ao jeito da v15 (nao atras/embaixo):
  encolhido, tiro procedural, voo, espatifada e levantada com os
  enquadramentos/poses da v15.
- Alienígenas NAO ajudam mais ele a levantar e nao aparecem no gancho.
  Os dois (modelo rigado do Daniel) entram no trecho dos pulos
  (5,66-12,89s) PULANDO que nem Mario, que nem ele: mesma pose,
  trajetoria, timing e poeira de impulso/pouso do protagonista,
  um de cada lado atras (escala 0,90), contato legivel.
- Resto aprovado mantido (narracao voz-v14 1x, raio X flutuando no
  fundo roxo sem plano, dedos sincronizados, foguete
  buraco/interior/porta/desaba, sem glitch, cientista). Backup
  build_lua_v16.py.bak. Conferido em frames 0,25/0,55/1,60/5,20/5,50s
  (gancho v15, sem alienigena) e 5,88/6,36/7,29/8,17/9,98/11,79s
  (pulos sincronizados com poeira), mais frames 13/154 do blend
  empacotado pelo caminho de visibilidade do render.
- Pacote Buildkite: blend v17 (~91 MB, 861 frames, 480x854, 0
  texturas externas), entrada/voz-v14.mp3, pipeline TOTAL=861
  apontando pro asset da Release v8. Daniel mandou corrigir e
  renderizar; nada postado.
