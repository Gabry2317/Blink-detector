import cv2
import numpy as np
import mediapipe as mp
import json
import pydirectinput
from pynput.keyboard import Controller, Key
import platform

#setup keyboard 
sistema = platform.system()
pydirectinput.PAUSE = 0
kb = Controller()

#leggi json 
with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
SOGLIA = config["SOGLIA"]
ERROR_FIX = config["ERROR_FIX"]
KEY = config["KEY"]

SX = [33, 160, 158, 133, 153, 144]
DX = [362, 385, 387, 263, 373, 380]

mesh = mp.solutions.face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True)

def ear(p):
    return (np.linalg.norm(p[1] - p[5]) + np.linalg.norm(p[2] - p[4])) / (2 * np.linalg.norm(p[0] - p[3]))

def premi(stato):
    global premuto
    if stato and not premuto:
        if sistema == "Windows":
            pydirectinput.keyDown(KEY)
        elif sistema == "Linux":
            kb.press(KEY)
        premuto = True
    elif not stato and premuto:
        if sistema == "Windows":
            pydirectinput.keyUp(KEY)
        elif sistema == "Linux":
            kb.release(KEY)
        premuto = False

cap = cv2.VideoCapture(0)
chiusi = 0
premuto = False

try:
    while True:
        ok, frame = cap.read()
        if not ok:
            break

        h, w = frame.shape[:2]
        res = mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        if res.multi_face_landmarks:
            pts = np.array([(p.x * w, p.y * h) for p in res.multi_face_landmarks[0].landmark])
            e = (ear(pts[SX]) + ear(pts[DX])) / 2
            chiusi = chiusi + 1 if e < SOGLIA else 0

            if chiusi >= ERROR_FIX:
                cv2.putText(frame, "OCCHI CHIUSI", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                premi(True)
            else:
                premi(False)

            cv2.putText(frame, f"EAR {e:.2f}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            chiusi = 0
            premi(False)

        cv2.imshow("occhi", frame)
        if cv2.waitKey(1) == 27:  # ESC per uscire
            break
finally:
    pydirectinput.keyUp(KEY)
    kb.release(KEY)
    cap.release()
    cv2.destroyAllWindows()