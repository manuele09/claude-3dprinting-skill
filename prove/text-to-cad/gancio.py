"""Gancio da parete robusto, dalla ricetta estratta dal video Slant 3D 9-7Ky6kjXkk.

Modellato già orientato per la stampa: la faccia che va contro la parete sta sul piatto (z = 0).
Assi: X = larghezza del gancio, Y = verticale sul muro (in uso), Z = distanza dal muro.

Check: cad model dfm "$ID" --process printing --technology fdm --material pla --layer-height 0.2 --nozzle 0.4
"""

import math

import build123d as bd
from cad import model

# --- Parametri (valori di prova, non presi dal video) -------------------------------------------
D_VITE = 4.0          # vite da legno da 4 mm
GIOCO_FORO = 0.5      # foro passante = vite + gioco
D_TESTA = 8.0         # testa della vite
GIOCO_TESTA = 1.0
SEDE = 6.0            # plastica stretta tra testa e muro (mm)

L = 45.0              # lunghezza del braccio, dalla base alla punta
ALFA = 55.0           # angolo tra braccio e muro (gradi)
B = 20.0              # larghezza del gancio (asse X)
H = 50.0              # altezza totale sul muro
T_ALETTA = 4.0        # spessore dell'aletta superiore
U_GOLA = 22.0         # quota (sul muro) del fondo della gola tra braccio e aletta
U_FORO = 13.0         # quota del foro della vite
SMUSSO_CRESTA = 6.0   # smussi laterali che fanno convergere il carico in una cresta


def profilo_uv():
    """Profilo laterale nel piano (u = verticale sul muro, v = distanza dal muro)."""
    a = math.radians(ALFA)
    punta = (L * math.cos(a), L * math.sin(a))
    return [(0.0, 0.0), punta, (U_GOLA, T_ALETTA), (H, T_ALETTA), (H, 0.0)]


def gancio_body():
    # Plane.YZ: x locale -> Y globale (u), y locale -> Z globale (v); estrusione lungo +X.
    schizzo = bd.Polygon(*profilo_uv(), align=None)
    corpo = bd.extrude(bd.Plane.YZ * schizzo, amount=B)

    # Cresta: smussa i due spigoli lunghi della faccia superiore del braccio (quella rivolta verso la gola).
    a = math.radians(ALFA)
    punta = bd.Vector(0, L * math.cos(a), L * math.sin(a))
    gola = bd.Vector(0, U_GOLA, T_ALETTA)
    direzione = (punta - gola).normalized()
    spigoli = [
        e for e in corpo.edges()
        if abs(abs(e.tangent_at(0.5).dot(direzione)) - 1) < 1e-6
        and abs((e.center() - gola).cross(direzione).dot(bd.Vector(1, 0, 0))) < 1e-6
    ]
    corpo = bd.chamfer(spigoli, length=SMUSSO_CRESTA)

    # Foro della vite: perpendicolare al muro (verticale in stampa), al centro della larghezza.
    foro = bd.Pos(-B / 2, U_FORO, 0) * bd.Cylinder(
        (D_VITE + GIOCO_FORO) / 2, 200, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
    )
    sede_testa = bd.Pos(-B / 2, U_FORO, SEDE) * bd.Cylinder(
        (D_TESTA + GIOCO_TESTA) / 2, 200, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
    )
    corpo = corpo - foro - sede_testa

    corpo.label = "gancio"
    corpo.color = "#e8742a"
    from bd_materials import plastics
    from bd_materials.processes import fdm
    corpo.material = plastics.pla(process=fdm(layer_height_mm=0.2))
    return corpo


@model
def gancio():
    return gancio_body()


if __name__ == "__main__":
    gancio()
