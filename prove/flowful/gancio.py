"""Gancio da parete robusto (ricetta dal video Slant 3D 9-7Ky6kjXkk), versione CadQuery.

Orientamento di stampa: la faccia che va contro la parete sul piatto (z = 0).
Assi: X = larghezza, Y = verticale sul muro (in uso), Z = distanza dal muro.
"""
import math

import cadquery as cq

# ============================================================
# PARAMETERS (valori di prova, non presi dal video)
# ============================================================
screw_d = 4.0            # mm, vite da legno
hole_clearance = 0.5     # mm
head_d = 8.0             # mm, testa della vite
head_clearance = 1.0     # mm
seat = 6.0               # mm di plastica tra testa e muro

arm_length = 45.0        # mm, base -> punta
arm_angle = 55.0         # gradi tra braccio e muro
width = 20.0             # mm, asse X
height = 50.0            # mm, altezza totale sul muro
flange_t = 4.0           # mm, spessore aletta
throat_u = 22.0          # mm, quota del fondo della gola
hole_u = 13.0            # mm, quota del foro
ridge_chamfer = 6.0      # mm, smussi della cresta

# ============================================================
# MODEL
# ============================================================
a = math.radians(arm_angle)
tip = (arm_length * math.cos(a), arm_length * math.sin(a))
profile = [(0, 0), tip, (throat_u, flange_t), (height, flange_t), (height, 0)]

# Piano YZ: x locale = Y globale (u), y locale = Z globale (v); estrusione lungo X.
body = cq.Workplane("YZ").polyline(profile).close().extrude(width)

# Cresta: smussa i due spigoli lunghi della faccia superiore del braccio.
d = (tip[0] - throat_u, tip[1] - flange_t)
n = math.hypot(*d)
upper_normal = cq.Vector(0, d[1] / n, -d[0] / n)  # normale nel piano YZ, verso la gola
if upper_normal.y < 0:
    upper_normal = -upper_normal
upper_face = max(body.faces().vals(), key=lambda f: f.normalAt().dot(upper_normal))
body = body.newObject([upper_face]).edges("not |X").chamfer(ridge_chamfer)

# Foro della vite (verticale in stampa) e sede della testa.
x_mid = width / 2
hole = cq.Workplane("XY").center(x_mid, hole_u).circle((screw_d + hole_clearance) / 2).extrude(200)
counterbore = (cq.Workplane("XY").workplane(offset=seat)
               .center(x_mid, hole_u).circle((head_d + head_clearance) / 2).extrude(200))
body = body.cut(hole).cut(counterbore)

# ============================================================
# EXPORT
# ============================================================
cq.exporters.export(body, "gancio.stl", tolerance=0.01, angularTolerance=0.1)
cq.exporters.export(body, "gancio.step")
