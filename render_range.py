# Renderiza um trecho de frames do .blend, escondendo os outros cenarios
# (grupo pelo offset X mais proximo; troca so nos cortes de cena).
import bpy, os, sys
argv = sys.argv[sys.argv.index('--') + 1:]
start, end = int(argv[0]), int(argv[1])
BASE = os.getcwd()
sc = bpy.context.scene
keep = {'RigPsxMan', 'PsxMan', 'RigCientista', 'Sun', 'Fill', 'Cam', 'JitterRef'}
groups = {}
for o in sc.objects:
    if o.name in keep or o.name.startswith('Cientista_'):
        continue
    gx = int(round(o.matrix_world.translation.x / 20.0)) * 20
    groups.setdefault(gx, []).append(o)

def set_for(f):
    t = (f - 1) / 24
    for lim, gx in [(3.47, 0), (10.19, 20), (14.89, 40), (23.47, 60),
                    (30.37, 80), (35.14, 100)]:
        if t < lim:
            return gx
    return 120

ANIM_HIDE = set()
for o in sc.objects:
    if o.animation_data and o.animation_data.action:
        if any(fc.data_path == 'hide_render' for fc in o.animation_data.action.fcurves):
            ANIM_HIDE.add(o.name)
sc.cycles.samples = 3
sc.render.threads_mode = 'AUTO'
os.makedirs(BASE + '/frames', exist_ok=True)
for f in range(start, end + 1):
    path = f'{BASE}/frames/frame_{f:04d}.png'
    if os.path.exists(path):
        continue
    gx = set_for(f)
    sc.frame_set(f)  # reaplica hide_render chaveado dos props
    for g, objs in groups.items():
        for o in objs:
            if g != gx:
                o.hide_render = True
            elif o.name not in ANIM_HIDE:
                o.hide_render = False
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
print('RANGE OK', start, end)
