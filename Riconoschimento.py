import json, math, sys
import cv2
import mediapipe as mp

cfg = json.load(open("config.json"))
SOGLIA, ERROR_FIX, KEY = cfg["SOGLIA"], cfg["ERROR_FIX"], cfg["KEY"]

if sys.platform.startswith("win"):
    import pydirectinput
    def tasto(giu):
        (pydirectinput.keyDown if giu else pydirectinput.keyUp)(KEY)
else:
    from evdev import UInput, ecodes as ec
    code = ec.ecodes["KEY_" + {"shift": "LEFTSHIFT", "ctrl": "LEFTCTRL"}.get(KEY, KEY.upper())]
    ui = UInput({ec.EV_KEY: [code]})
    def tasto(giu):
        ui.write(ec.EV_KEY, code, int(giu)); ui.syn()

cap = cv2.VideoCapture(0)
mesh = mp.solutions.face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True)
OCCHI = ([33, 160, 158, 133, 153, 144], [362, 385, 387, 263, 373, 380])

def d(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

def ear(lm, i):
    p = [lm[k] for k in i]
    return (d(p[1], p[5]) + d(p[2], p[4])) / (2 * d(p[0], p[3]))

premuto = False
try:
    while True:
        ok, frame = cap.read()
        r = ok and mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        if r and r.multi_face_landmarks:
            lm = r.multi_face_landmarks[0].landmark
            e = (ear(lm, OCCHI[0]) + ear(lm, OCCHI[1])) / 2
            if not premuto and e < SOGLIA:
                tasto(True); premuto = True
            elif premuto and e > SOGLIA + ERROR_FIX:
                tasto(False); premuto = False
finally:
    if premuto:
        tasto(False)
