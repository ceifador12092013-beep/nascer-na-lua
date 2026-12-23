# Renderiza um trecho de frames do .blend, escondendo os outros cenarios
# (grupo pelo offset X mais proximo; troca so nos cortes de cena).
import bpy, os, sys
argv = sys.argv[sys.argv.index('--') + 1:]
start, end = int(argv[0]), int(argv[1])
BASE = os.path.expanduser("~/workspace/ps1-lowpoly/nascer-na-lua")
sc = bpy.context.scene
keep = {'RigPsxMan', 'PsxMan', 'RigCientista', 'Sun', 'Fill', 'Cam', 'JitterRef'}
groups = {}
for o in sc.objects:
    if o.name in keep or o.name.startswith('Cientista_'):
        continue
    gx = int(round(o.matrix_world.translation.x / 20.0)) * 20
    groups.setdefault(gx, []).append(o)

def set_for(f):
    # v8/v9: gancho canhao 140, pulos Lua 160, raio X 60, Terra 80,
    # cadeira 100, laboratorio 120 (tempos exibidos do voz-v8)
    t = (f - 1) / 24
    for lim, gx in [(3.47, 140), (8.17, 160), (16.75, 60), (23.65, 80),
                    (28.42, 100)]:
        if t < lim:
            return gx
    return 120

ANIM_HIDE = set()
for o in sc.objects:
    if o.animation_data and o.animation_data.action:
        if any(fc.data_path == 'hide_render' for fc in o.animation_data.action.fcurves):
            ANIM_HIDE.add(o.name)
sc.cycles.samples = 3
sc.render.threads_mode = 'FIXED'
sc.render.threads = 1
os.makedirs(BASE + '/frames', exist_ok=True)
for f in range(start, end + 1):
    path = f'{BASE}/frames/frame_{f:04d}.png'
    if os.path.exists(path):
        continue
    gx = set_for(f)
    sc.frame_set(f)  # reaplica hide_render chaveado dos props
    for g, objs in groups.items():
        for o in objs:
            # visible_camera: hide_render de alguns objetos (domos de ceu)
            # e animado e o render reaplica a animacao, desfazendo o hide
            o.visible_camera = (g == gx)
            if g == gx and o.name not in ANIM_HIDE:
                o.hide_render = False
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
print('RANGE OK', start, end)
