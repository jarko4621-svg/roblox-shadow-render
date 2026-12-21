# yawn_anim.py - "Why do your eyes water when you yawn?" Zack-style 3D short
# 450 frames, 30 fps, 15 s, 8 shots, loop (frame 450 == frame 0 pose/camera).
# Portable: no absolute paths. doc_pose.py must sit next to this file (or on sys.path).
# Usage:
#   blender -b kitchen.blend -P yawn_anim.py -- --out frames --start 0 --end 449 \
#           --width 1080 --samples 32 --device AUTO
#   blender -b kitchen.blend -P yawn_anim.py -- --out test --frames 30,110,175,250,305,360,400,449 \
#           --width 360 --samples 12 --device CPU
# Existing frame_XXXX.png files are skipped (resume) unless --force is given.
# Voice: voice.mp3 (13.69 s, male EN) starts at frame 5 (167 ms) in the final edit.
# ENVELOPE below is the measured loudness of that exact voice.mp3 per frame,
# so the kid's jaw follows the voice. Mom's mouth stays closed the whole time.
import bpy, math, os, sys, time
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_pose as D

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default):
    return argv[argv.index(name) + 1] if name in argv else default
OUT = os.path.abspath(arg("--out", "frames"))
WIDTH = int(arg("--width", "1080"))
SAMPLES = int(arg("--samples", "32"))
DEVICE = arg("--device", "AUTO").upper()
FORCE = "--force" in argv
if "--frames" in argv:
    FRAMES = [int(x) for x in arg("--frames", "0").split(",") if x.strip() != ""]
else:
    FRAMES = list(range(int(arg("--start", "0")), int(arg("--end", "449")) + 1))
os.makedirs(OUT, exist_ok=True)

ENVELOPE = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.004, 0.304, 0.376, 0.538, 1.0, 1.0, 1.0, 0.823, 0.823, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.534, 0.649, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.815, 0.504, 0.416, 0.955, 1.0, 1.0, 1.0, 0.772, 0.639, 0.527, 0.527, 0.527, 0.413, 0.402, 0.413, 0.413, 0.413, 0.39, 0.376, 0.319, 0.294, 0.267, 0.201, 0.266, 0.719, 0.719, 0.719, 0.706, 0.684, 0.454, 0.358, 0.339, 0.149, 0.104, 0.104, 0.094, 0.088, 0.024, 0.006, 0.004, 0.005, 0.005, 0.005, 0.004, 0.004, 0.004, 0.003, 0.002, 0.001, 0.001, 0.269, 0.588, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.771, 0.997, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.874, 0.588, 0.537, 0.432, 0.427, 0.198, 0.582, 0.71, 0.71, 0.71, 0.444, 0.125, 1.0, 1.0, 1.0, 1.0, 0.996, 0.632, 0.725, 0.725, 0.725, 0.607, 0.607, 0.607, 0.221, 0.382, 0.39, 0.578, 0.631, 0.838, 1.0, 1.0, 1.0, 0.968, 0.42, 0.377, 0.314, 0.25, 0.185, 0.195, 0.209, 0.209, 0.209, 0.174, 0.125, 0.008, 0.091, 0.611, 0.611, 0.611, 0.519, 0.472, 0.399, 0.356, 0.34, 0.34, 0.34, 0.825, 0.825, 0.825, 0.8, 0.8, 0.8, 0.664, 0.486, 0.378, 0.588, 0.588, 0.588, 0.526, 0.661, 0.706, 0.817, 0.817, 0.817, 0.85, 0.85, 0.85, 0.789, 0.789, 0.76, 0.583, 0.583, 0.583, 0.552, 0.536, 0.486, 0.557, 0.557, 0.687, 0.687, 0.687, 0.604, 0.604, 0.604, 0.594, 0.661, 0.685, 0.685, 0.685, 0.573, 0.476, 0.448, 0.448, 0.339, 0.31, 0.272, 0.142, 0.003, 0.003, 0.003, 0.004, 0.005, 0.005, 0.005, 0.005, 0.005, 0.005, 0.004, 0.056, 1.0, 1.0, 1.0, 1.0, 0.587, 0.072, 0.174, 0.558, 1.0, 1.0, 1.0, 1.0, 1.0, 0.614, 0.751, 0.751, 0.751, 0.665, 0.174, 0.098, 0.116, 0.116, 1.0, 1.0, 1.0, 1.0, 0.665, 0.609, 0.609, 0.609, 0.603, 0.48, 0.341, 0.51, 0.51, 0.51, 0.557, 0.647, 0.654, 0.654, 0.654, 0.562, 0.479, 0.479, 0.479, 0.321, 0.321, 0.136, 0.053, 0.053, 0.019, 0.08, 0.199, 0.295, 0.83, 1.0, 1.0, 1.0, 0.939, 0.844, 0.712, 0.089, 0.019, 0.026, 0.026, 0.026, 0.019, 0.016, 0.014, 0.012, 0.133, 0.375, 0.716, 0.806, 0.806, 0.904, 0.904, 0.904, 0.808, 0.638, 0.724, 0.749, 1.0, 1.0, 1.0, 1.0, 1.0, 0.719, 0.488, 0.302, 0.367, 0.566, 0.67, 0.67, 0.67, 0.309, 0.135, 0.113, 0.099, 0.113, 0.113, 0.113, 0.016, 0.006, 0.004, 0.214, 0.565, 0.71, 0.71, 0.71, 0.168, 1.0, 1.0, 1.0, 0.923, 0.923, 0.923, 0.433, 0.451, 0.451, 0.451, 0.345, 0.496, 0.496, 0.496, 0.479, 0.326, 0.234, 0.056, 0.058, 0.294, 0.294, 0.294, 0.365, 0.534, 0.534, 0.534, 0.412, 0.537, 0.833, 1.0, 1.0, 1.0, 1.0, 1.0, 0.767, 0.819, 0.819, 0.819, 0.725, 0.749, 0.749, 0.749, 0.698, 0.77, 0.777, 0.789, 0.789, 0.789, 0.528, 0.463, 0.386, 0.298, 0.298, 0.264, 0.264, 0.192, 0.192, 0.262, 0.27, 0.376, 0.376, 0.376, 0.336, 0.211, 0.552, 1.0, 1.0, 1.0, 0.639, 0.51, 0.285, 0.13, 0.056, 0.111, 0.209, 0.209, 0.209, 0.153, 0.068, 0.015, 0.002, 0.002, 0.002, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

# ---------------- scene / render setup (same look as approved photo) ----------------
sc = bpy.context.scene
sc.render.engine = "CYCLES"; c = sc.cycles
c.samples = SAMPLES; c.use_denoising = True
try: c.denoiser = "OPENIMAGEDENOISE"
except Exception: pass
c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2
c.transmission_bounces = 2; c.transparent_max_bounces = 4
c.use_adaptive_sampling = True; c.adaptive_threshold = 0.04
sc.render.use_simplify = True; sc.render.simplify_subdivision_render = 0
sc.render.resolution_x = WIDTH; sc.render.resolution_y = int(WIDTH * 16 / 9)
sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = "PNG"
sc.render.fps = 30
try:
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "Medium High Contrast"
except Exception:
    pass

def setup_device():
    if DEVICE == "CPU":
        c.device = "CPU"; print("DEVICE CPU", flush=True); return
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = backend; prefs.refresh_devices()
            gpus = [d for d in prefs.devices if d.type == backend]
            if gpus:
                for d in prefs.devices: d.use = (d.type == backend)
                c.device = "GPU"
                print("DEVICE GPU", backend, [d.name for d in gpus], flush=True); return
        except Exception as e:
            print("backend", backend, "unavailable:", e, flush=True)
    c.device = "CPU"; print("DEVICE CPU (no GPU found)", flush=True)
setup_device()

# hide onion-story props + pink rug + foreground chair (same as approved photo)
for o in bpy.data.objects:
    if o.name.startswith(("Knife", "Onion", "Board", "GasPuff")) or o.name in ("Rug", "ChairFront"):
        o.hide_render = True
    if "Lid" in o.name:
        o.hide_render = True

mom = bpy.data.objects["Mom_rig"]; kid = bpy.data.objects["Kid_rig"]
momb = bpy.data.objects["Mom_body"]; kidb = bpy.data.objects["Kid_body"]
cam = bpy.data.objects["Cam"]
for o in (mom, kid, cam):
    o.animation_data_clear()
sc.camera = cam

# ---------------- props built in code: tears, tear glands, pressure rings, sponge ----------------
def make_mat(name, color, alpha=1.0, emission=0.0, rough=0.05):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Alpha"].default_value = alpha
    b.inputs["Roughness"].default_value = rough
    if emission:
        b.inputs["Emission Color"].default_value = (*color, 1)
        b.inputs["Emission Strength"].default_value = emission
    try: m.surface_render_method = "DITHERED"
    except Exception: pass
    return m

tear_mat = make_mat("YawnTearMat", (0.05, 0.35, 0.85), alpha=0.88, emission=0.12, rough=0.02)
TEAR_BASE = [(0.138, -0.962, 1.148, 0.0085), (0.222, -0.962, 1.148, 0.0085),
             (0.140, -0.962, 1.102, 0.0065), (0.220, -0.962, 1.102, 0.0065)]
tears = []
for i, (x, y, z, r) in enumerate(TEAR_BASE):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=r, location=(x, y, z))
    d = bpy.context.object; d.name = f"YawnTear{i}"
    for v in d.data.vertices:  # taper top into a teardrop point
        t = max(0.0, v.co.z / r); shrink = 1.0 - 0.82 * (t ** 1.5)
        v.co.x *= shrink; v.co.y *= shrink; v.co.z *= 1.55
    d.data.materials.append(tear_mat); bpy.ops.object.shade_smooth()
    tears.append(d)

gland_mat = make_mat("TearGlandMat", (1.0, 0.30, 0.04), alpha=0.95, emission=4.0, rough=0.2)
glands = []
for i, x in enumerate((0.130, 0.230)):  # outer corners of the kid's eyes
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.008,
                                         location=(x, -0.960, 1.158))
    g = bpy.context.object; g.name = f"TearGland{i}"
    g.data.materials.append(gland_mat); bpy.ops.object.shade_smooth(); glands.append(g)

ring_mat = make_mat("PressureRingMat", (0.0, 0.55, 1.0), alpha=0.6, emission=1.2, rough=0.1)
rings = []
for i in range(2):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.135, minor_radius=0.0035,
                                     location=(0.18, -0.90, 1.13),
                                     rotation=(math.radians(90), 0, 0))
    r = bpy.context.object; r.name = f"PressureRing{i}"
    r.data.materials.append(ring_mat); rings.append(r)

# sponge (shot 7): yellow rounded block with procedural pores
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.50, -0.88, 0.82))
sponge = bpy.context.object; sponge.name = "Sponge"
bev = sponge.modifiers.new("bev", "BEVEL"); bev.width = 0.06; bev.segments = 4
sub = sponge.modifiers.new("sub", "SUBSURF"); sub.levels = 2; sub.render_levels = 2
smat = bpy.data.materials.new("SpongeMat"); smat.use_nodes = True
nt = smat.node_tree; bsdf = nt.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (1.0, 0.52, 0.0, 1)
bsdf.inputs["Emission Color"].default_value = (1.0, 0.45, 0.0, 1)
bsdf.inputs["Emission Strength"].default_value = 0.18
bsdf.inputs["Roughness"].default_value = 0.9
try:
    vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 28.0
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.6
    nt.links.new(vor.outputs["Distance"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
except Exception as e:
    print("sponge pores skipped:", e)
sponge.data.materials.append(smat); bpy.ops.object.shade_smooth()

drop_mat = make_mat("SpongeDropMat", (0.1, 0.5, 1.0), alpha=0.9, emission=0.25, rough=0.02)
drops = []
for i in range(6):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.012,
                                         location=(0.66, -0.88, 0.6))
    d = bpy.context.object; d.name = f"SpongeDrop{i}"; d.scale = (0.8, 0.8, 1.5)
    d.data.materials.append(drop_mat); bpy.ops.object.shade_smooth(); drops.append(d)

# ---------------- shots ----------------
# (start, end_inclusive, cam_from, cam_to, look_from, look_to, lens_from, lens_to)
SHOTS = [
    (0,   71,  (-0.02,-2.30,1.28), (0.02,-2.06,1.24), (-0.10,-0.30,0.98), (-0.04,-0.35,1.00), 24, 25),  # 1 hook yawn
    (72,  141, (-0.42,-2.25,1.30), (-0.30,-2.12,1.27), (-0.08,-0.35,0.97), (-0.06,-0.37,0.98), 25, 26),  # 2 face squeezes
    (142, 212, (0.18,-1.58,1.20), (0.18,-1.44,1.18), (0.18,-0.90,1.12), (0.18,-0.90,1.13), 38, 40),  # 3 tear glands close
    (213, 282, (0.52,-1.88,1.26), (0.38,-1.80,1.22), (0.14,-0.85,1.05), (0.15,-0.85,1.04), 33, 34),  # 4 pressure, tears out
    (283, 317, (0.38,-2.38,1.32), (0.30,-2.28,1.30), (-0.08,-0.30,0.96), (-0.06,-0.32,0.97), 24, 24), # 5 not sad
    (318, 385, (-0.30,-2.30,1.30), (-0.18,-2.16,1.27), (-0.06,-0.35,0.97), (-0.04,-0.37,0.98), 25, 26), # 6 squeezing eyes
    (386, 409, (0.12,-2.42,1.32), (0.10,-2.34,1.30), (-0.02,-0.35,0.95), (-0.02,-0.35,0.96), 24, 24), # 7 sponge
    (410, 449, (0.10,-2.34,1.30), (-0.02,-2.30,1.28), (-0.02,-0.35,0.96), (-0.10,-0.30,0.98), 24, 24), # 8 loop back to shot 1
]

def clamp01(x): return max(0.0, min(1.0, x))
def smooth(x): x = clamp01(x); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def lerp3(a, b, t): return tuple(lerp(a[i], b[i], t) for i in range(3))
def shot_of(f):
    for i, s in enumerate(SHOTS):
        if s[0] <= f <= s[1]: return i, s
    return len(SHOTS) - 1, SHOTS[-1]

# kid expressions per shot (start, end); jawOpen is driven separately
YAWN_A = {"eyeBlinkLeft":.35,"eyeBlinkRight":.35,"browInnerUp":.30,"cheekSquintLeft":.30,"cheekSquintRight":.30,"mouthFunnel":.10,"noseSneerLeft":.15,"noseSneerRight":.15}
YAWN_B = {"eyeBlinkLeft":.70,"eyeBlinkRight":.70,"browInnerUp":.50,"cheekSquintLeft":.55,"cheekSquintRight":.55,"mouthFunnel":.20,"noseSneerLeft":.30,"noseSneerRight":.30}
CURIOUS = {"browInnerUp":.55,"eyeWideLeft":.45,"eyeWideRight":.45,"mouthSmileLeft":.25,"mouthSmileRight":.25}
SQUEEZE = {"eyeBlinkLeft":.78,"eyeBlinkRight":.78,"cheekSquintLeft":.72,"cheekSquintRight":.72,"eyeSquintLeft":.6,"eyeSquintRight":.6,"noseSneerLeft":.42,"noseSneerRight":.42,"browDownLeft":.3,"browDownRight":.3}
SQUEEZE_SOFT = {"eyeBlinkLeft":.5,"eyeBlinkRight":.5,"cheekSquintLeft":.55,"cheekSquintRight":.55,"eyeSquintLeft":.4,"eyeSquintRight":.4,"noseSneerLeft":.3,"noseSneerRight":.3,"eyeWideLeft":.15,"eyeWideRight":.15}
HAPPY = {"mouthSmileLeft":.85,"mouthSmileRight":.85,"cheekSquintLeft":.45,"cheekSquintRight":.45,"browInnerUp":.35,"eyeWideLeft":.3,"eyeWideRight":.3}
KID_EXPR = [(YAWN_A, YAWN_B), (CURIOUS, SQUEEZE), (SQUEEZE, SQUEEZE_SOFT),
            (SQUEEZE, SQUEEZE_SOFT), (HAPPY, HAPPY), (CURIOUS, SQUEEZE),
            (HAPPY, HAPPY), (HAPPY, YAWN_A)]
MOM_SURPRISED = {"eyeWideLeft":.7,"eyeWideRight":.7,"browInnerUp":.8,"browOuterUpLeft":.6,"browOuterUpRight":.6,"mouthSmileLeft":.15,"mouthSmileRight":.15}
MOM_SMILE = {"mouthSmileLeft":.65,"mouthSmileRight":.65,"cheekSquintLeft":.4,"cheekSquintRight":.4,"browInnerUp":.3}
MOM_EXPR = [(MOM_SURPRISED, MOM_SURPRISED), (MOM_SURPRISED, MOM_SURPRISED),
            (MOM_SURPRISED, MOM_SURPRISED), (MOM_SURPRISED, MOM_SURPRISED),
            (MOM_SURPRISED, MOM_SMILE), (MOM_SURPRISED, MOM_SURPRISED),
            (MOM_SMILE, MOM_SMILE), (MOM_SMILE, MOM_SURPRISED)]

def set_face(body, expr, jaw, blink):
    for kb in body.data.shape_keys.key_blocks:
        if not kb.name.startswith("!ex-"): continue
        name = kb.name[4:]
        if name == "jawOpen": kb.value = clamp01(jaw)
        elif name in ("eyeBlinkLeft", "eyeBlinkRight"):
            kb.value = clamp01(max(expr.get(name, 0.0) * 1.4, blink))
        else: kb.value = clamp01(expr.get(name, 0.0) * 1.4)

def blink_at(f, times):
    for t0 in times:
        if t0 <= f <= t0 + 7:
            ph = (f - t0) / 7.0
            return math.sin(ph * math.pi)
    return 0.0

def reset_pose(arm):
    for pb in arm.pose.bones:
        pb.rotation_mode = "XYZ"; pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)

def pose_frame(f):
    si, (s0, s1, cam_a, cam_b, look_a, look_b, lens_a, lens_b) = shot_of(f)
    t = (f - s0) / max(1, (s1 - s0)); ts = smooth(t)
    env = ENVELOPE[f] if 0 <= f < len(ENVELOPE) else 0.0
    ph = 2 * math.pi * f / 450.0  # periodic: frame 450 == frame 0 (seamless loop)

    reset_pose(kid); reset_pose(mom)
    bob_k = 0.008 * math.sin(ph * 24); bob_m = 0.006 * math.sin(ph * 20 + 1.3)
    kid.location = (0.18, -0.78, bob_k)
    kid.rotation_euler = (0, 0, math.radians(-4 + 1.2 * math.sin(ph * 12)))
    mom.location = (-0.48, -0.02, bob_m)
    mom.rotation_euler = (0, 0, math.radians(10 + 1.0 * math.sin(ph * 10 + 0.7)))

    swing = 5.0 * math.sin(ph * 15)
    D.pose_arms(kid, yaw_deg=-4, swing_L=swing, swing_R=-swing,
                up_fwd=6 + 2.5 * math.sin(ph * 15 + 0.6), fore_fwd=8,
                elbow=18 + 3 * math.sin(ph * 15), out=0.24, fore_out=0.20)
    D.relaxed_hands(kid)
    D.pose_arms(mom, yaw_deg=10, swing_L=-swing * 0.6, swing_R=swing * 0.6,
                up_fwd=4, fore_fwd=6, elbow=16, out=0.20, fore_out=0.16)
    D.relaxed_hands(mom)

    # head / spine motion per shot (small angles, arms stay natural at the sides)
    nod = tilt = yaw = 0.0
    if si == 0:   nod = lerp(-2, 5, ts); tilt = 3 * math.sin(ph * 6)          # head tips back in the yawn
    elif si == 1: nod = 4 * math.sin(t * math.pi); yaw = lerp(0, -6, ts)
    elif si == 2: nod = lerp(3, -2, ts); tilt = 2.5 * math.sin(ph * 8)
    elif si == 3: nod = lerp(-3, 4, ts); tilt = lerp(-3, 3, ts)
    elif si == 4: yaw = 9 * math.sin(t * math.pi * 3) * (1 - t * 0.4)        # "not sad" head shake
    elif si == 5: nod = 5 * math.sin(t * math.pi * 2); tilt = 3 * math.sin(ph * 10)
    elif si == 6: yaw = lerp(0, 20, ts); nod = 3 * math.sin(t * math.pi)     # look at the sponge
    else:         yaw = lerp(20, 0, ts); nod = lerp(0, -2, ts)               # back to shot-1 start
    head = kid.pose.bones["head"]
    D.rot_world(kid, head, D.Z, yaw); D.rot_world(kid, head, D.X, nod); D.rot_world(kid, head, D.Y, tilt)
    D.rot_world(kid, kid.pose.bones["spine03"], D.X, nod * 0.35)
    mhead = mom.pose.bones["head"]
    D.rot_world(mom, mhead, D.Z, -8 + 3 * math.sin(ph * 5))  # mom watches the kid, mouth closed
    D.rot_world(mom, mhead, D.X, 2.5 * math.sin(ph * 7 + 1.0))

    # ---- faces: only the kid talks (jaw from the voice envelope); mom jaw ~ 0
    ea, eb = KID_EXPR[si]
    expr = {k: lerp(ea.get(k, 0.0), eb.get(k, 0.0), ts) for k in set(ea) | set(eb)}
    talk = 0.10 + env * 0.55
    if si == 0:    jaw = max(lerp(0.55, 1.0, smooth(t / 0.45)), talk)        # big hook yawn
    elif si == 1:  jaw = max(talk, 0.95 * math.exp(-((f - 103) / 9.0) ** 2)) # yawn on "yawn,"
    elif si == 7:  jaw = lerp(max(talk, 0.35), 0.55, ts)                     # loop: back to frame-0 jaw
    else:          jaw = talk
    jaw = clamp01(jaw)
    set_face(kidb, expr, jaw, blink_at(f, (255, 300, 392)))
    ma, mb = MOM_EXPR[si]
    mexpr = {k: lerp(ma.get(k, 0.0), mb.get(k, 0.0), ts) for k in set(ma) | set(mb)}
    set_face(momb, mexpr, 0.02, blink_at(f, (60, 150, 240, 330, 420)))
    try: D.rot_world(kid, kid.pose.bones["jaw"], D.Y, jaw * 14)
    except Exception as e: print("jaw bone:", e)

    # ---- tears: grow, roll down the cheeks in shot 4, shrink when "not sad"
    if si == 0:   tear_s, roll = lerp(0.6, 1.15, ts), 0.0
    elif si == 1: tear_s, roll = 1.1, 0.15 * t
    elif si == 2: tear_s, roll = 1.15 + 0.1 * math.sin(ph * 30), 0.15
    elif si == 3: tear_s, roll = lerp(1.2, 1.3, ts), lerp(0.15, 1.0, ts)
    elif si == 4: tear_s, roll = lerp(1.0, 0.15, ts), lerp(1.0, 0.0, ts)
    elif si == 5: tear_s, roll = lerp(0.2, 0.9, ts), 0.1 * t
    elif si == 6: tear_s, roll = lerp(0.7, 0.35, ts), 0.1
    else:         tear_s, roll = lerp(0.35, 0.6, ts), lerp(0.1, 0.0, ts)
    for i, d in enumerate(tears):
        x, y, z, r = TEAR_BASE[i]
        out = 0.012 * roll * (1 if x > 0.18 else -1)
        d.location = (x + out, y, z - roll * (0.055 if i < 2 else 0.085) + bob_k)
        s = tear_s * 1.25 * (1.0 + 0.06 * math.sin(ph * 36 + i))
        d.scale = (0.8 * s, 0.5 * s, 1.0 * s)
        d.hide_render = tear_s < 0.18

    # ---- tear glands glow in shots 3-4, pressure rings in shot 4
    gland_on = si in (2, 3)
    for i, g in enumerate(glands):
        g.hide_render = not gland_on
        pulse = 1.0 + 0.45 * math.sin(ph * 45 + i * 1.7)
        g.scale = (pulse, pulse, pulse)
        g.location = (0.130 if i == 0 else 0.230, -0.960, 1.158 + bob_k)
    for i, r in enumerate(rings):
        r.hide_render = si != 3
        if si == 3:
            p = ((f - 213) / 22.0 + i * 0.5) % 1.0
            rs = lerp(1.15, 0.80, p)
            r.scale = (rs, rs, rs)
            r.location = (0.18, -0.90, 1.13 + bob_k)

    # ---- sponge squeezes in shot 7, shrinks away for the loop
    if si == 6:
        sq = 0.5 + 0.5 * math.sin(t * math.pi * 3)          # three squeezes
        sponge.hide_render = False
        sponge.scale = (lerp(0.26, 0.20, sq), 0.18, lerp(0.21, 0.27, sq))
        sponge.rotation_euler = (0, 0, math.radians(6 * math.sin(t * math.pi * 3)))
        sponge.location = (0.50, -0.88, 0.82 + 0.02 * math.sin(ph * 24))
    elif si == 7 and t < 0.25:
        k = 1.0 - t / 0.25
        sponge.hide_render = False
        sponge.scale = (0.27 * k, 0.19 * k, 0.26 * k)
    else:
        sponge.hide_render = True
    for i, d in enumerate(drops):
        d.hide_render = si != 6
        if si == 6:
            fall = ((f * 3 + i * 7) % 18) / 18.0
            d.location = (0.43 + 0.028 * i, -0.88, 0.66 - fall * 0.38)
            ds = 1.0 - fall * 0.4; d.scale = (0.8 * ds, 0.8 * ds, 1.5 * ds)

    # ---- camera (moves in every shot)
    pos = Vector(lerp3(cam_a, cam_b, ts)); look = Vector(lerp3(look_a, look_b, ts))
    cam.location = pos; cam.data.lens = lerp(lens_a, lens_b, ts)
    cam.rotation_euler = (look - pos).to_track_quat("-Z", "Y").to_euler()
    try:
        cam.data.dof.use_dof = True
        cam.data.dof.focus_distance = (look - pos).length
        cam.data.dof.aperture_fstop = 4.0
    except Exception:
        pass
    bpy.context.view_layer.update()

t_all = time.time(); done = skipped = 0
for f in FRAMES:
    out = os.path.join(OUT, f"frame_{f:04d}.png")
    if os.path.exists(out) and not FORCE:
        skipped += 1; print(f"SKIP {f} (exists)", flush=True); continue
    t0 = time.time()
    pose_frame(f)
    sc.render.filepath = out
    bpy.ops.render.render(write_still=True)
    done += 1
    print(f"FRAME {f} shot{shot_of(f)[0]+1} {time.time()-t0:.1f}s", flush=True)
print(f"DONE rendered={done} skipped={skipped} total={(time.time()-t_all)/60:.1f}min", flush=True)
