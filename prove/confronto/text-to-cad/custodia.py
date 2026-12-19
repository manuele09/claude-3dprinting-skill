"""Custodia per Raspberry Pi Zero (e variante Pi 4) con coperchio a scatto.

FDM, PLA, strato 0.2 mm, ugello 0.4 mm. Unità mm, +Z in alto.
Base e coperchio sono modellati già orientati per la stampa; l'assieme li mostra montati.

Check: cad model dfm "$ID" --process printing --technology fdm --material pla --layer-height 0.2
"""
import build123d as bd
from cad import model

# --- Scheda (Pi Zero) -------------------------------------------------------------------
BOARD_L = model.param("board_l", 65.0, min=30, max=150, unit="mm")
BOARD_W = model.param("board_w", 30.0, min=20, max=120, unit="mm")
BOARD_T = model.param("board_t", 1.6, min=0.8, max=3, unit="mm")
COMP_H = model.param("comp_h", 6.0, min=1, max=30, unit="mm")        # componenti sopra la scheda
HOLE_OFF = model.param("hole_off", 3.5, min=1, max=10, unit="mm")    # dai bordi sinistro e inferiore
HOLE_PX = model.param("hole_px", 58.0, min=10, max=140, unit="mm")   # interasse lungo X
HOLE_PY = model.param("hole_py", 23.0, min=5, max=110, unit="mm")    # interasse lungo Y

# --- Base -------------------------------------------------------------------------------
CLEAR = model.param("clearance", 1.0, min=0.2, max=5, unit="mm")     # gioco scheda-parete
WALL = model.param("wall", 2.0, min=1.2, max=5, unit="mm")
FLOOR = model.param("floor", 2.0, min=1, max=5, unit="mm")
TOP_GAP = model.param("top_gap", 2.0, min=0, max=10, unit="mm")      # aria sopra i componenti
CORNER_R = model.param("corner_r", 3.0, min=0.5, max=10, unit="mm")
POST_D = model.param("post_d", 6.0, min=4, max=10, unit="mm")
POST_H = model.param("post_h", 4.0, min=2, max=15, unit="mm")
PILOT_D = model.param("pilot_d", 2.2, min=1.5, max=3, unit="mm")
PILOT_DEPTH = model.param("pilot_depth", 4.0, min=1, max=15, unit="mm")
PORT_W = model.param("port_w", 12.0, min=2, max=40, unit="mm")
PORT_H = model.param("port_h", 6.0, min=2, max=20, unit="mm")

# --- Coperchio --------------------------------------------------------------------------
LID_T = model.param("lid_t", 2.0, min=1, max=5, unit="mm")
LIP_H = model.param("lip_h", 3.0, min=1, max=8, unit="mm")
LIP_GAP = model.param("lip_gap", 0.2, min=0.05, max=1, unit="mm")
LIP_T = model.param("lip_t", 1.2, min=0.8, max=3, unit="mm")
CHAMFER = model.param("chamfer", 0.5, min=0, max=1.5, unit="mm")
VENT_L = model.param("vent_l", 20.0, min=5, max=40, unit="mm")
VENT_W = model.param("vent_w", 2.0, min=1, max=5, unit="mm")
VENT_N = model.param("vent_n", 5, min=1, max=12)
VENT_PITCH = model.param("vent_pitch", 5.0, min=3, max=15, unit="mm")

# --- Incastri a scatto (cantilever, PLA) -------------------------------------------------
SNAP_W = model.param("snap_w", 6.0, min=3, max=15, unit="mm")        # larghezza braccio
SNAP_T = model.param("snap_t", 1.2, min=0.8, max=3, unit="mm")       # spessore braccio
SNAP_ENG = model.param("snap_eng", 0.5, min=0.2, max=1.5, unit="mm") # aggancio nella parete
SNAP_FLAT = model.param("snap_flat", 0.6, min=0.3, max=2, unit="mm") # altezza dente oltre la rampa
SNAP_ABOVE_BOARD = model.param("snap_above_board", 1.0, min=0.3, max=5, unit="mm")
WIN_PLAY = model.param("win_play", 0.3, min=0.1, max=1, unit="mm")   # gioco finestra-dente
PLA_MAX_STRAIN = 0.02                                                 # deformazione ammessa

PI_ZERO = dict(board_l=BOARD_L, board_w=BOARD_W, hole_px=HOLE_PX, hole_py=HOLE_PY)
# Modifica (requisito 14): Raspberry Pi 4, fori a 3.5 mm dal bordo sinistro e da quello inferiore
PI_4 = dict(board_l=85.0, board_w=56.0, hole_px=58.0, hole_py=49.0)


def dims(board_l, board_w, hole_px, hole_py):
    d = dict(board_l=board_l, board_w=board_w, hole_px=hole_px, hole_py=hole_py)
    d["il"] = board_l + 2 * CLEAR
    d["iw"] = board_w + 2 * CLEAR
    d["ol"] = d["il"] + 2 * WALL
    d["ow"] = d["iw"] + 2 * WALL
    d["board_z"] = FLOOR + POST_H                       # faccia inferiore della scheda
    d["board_top"] = d["board_z"] + BOARD_T
    d["inner_h"] = POST_H + BOARD_T + COMP_H + TOP_GAP  # dal fondo al coperchio
    d["base_h"] = FLOOR + d["inner_h"]
    # braccio a scatto: dalla faccia inferiore del coperchio fino sopra la scheda
    d["snap_z0"] = d["board_top"] + SNAP_ABOVE_BOARD
    d["snap_len"] = d["base_h"] - d["snap_z0"]
    d["hook_p"] = LIP_GAP + SNAP_ENG
    d["hook_top"] = d["snap_z0"] + d["hook_p"] + SNAP_FLAT
    strain = 1.5 * SNAP_T * SNAP_ENG / d["snap_len"] ** 2
    assert strain <= PLA_MAX_STRAIN, f"snap strain {strain:.4f} > {PLA_MAX_STRAIN}"
    d["snap_strain"] = strain
    holes = []
    for i in (0, 1):
        for j in (0, 1):
            holes.append((-board_l / 2 + HOLE_OFF + i * hole_px, -board_w / 2 + HOLE_OFF + j * hole_py))
    d["holes"] = holes
    return d


def rounded(l, w, r):
    return bd.RectangleRounded(l, w, r) if r > 0.01 else bd.Rectangle(l, w)


def base_body(d):
    shell = bd.extrude(rounded(d["ol"], d["ow"], CORNER_R), d["base_h"])
    cavity = bd.Pos(0, 0, FLOOR) * bd.extrude(rounded(d["il"], d["iw"], CORNER_R - WALL), d["inner_h"] + 1)
    body = shell - cavity
    for x, y in d["holes"]:
        body += bd.Pos(x, y, FLOOR) * bd.Cylinder(POST_D / 2, POST_H, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
        body -= bd.Pos(x, y, FLOOR + POST_H - PILOT_DEPTH) * bd.Cylinder(
            PILOT_D / 2, PILOT_DEPTH + 0.01, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    # apertura sul lato corto +X, bordo inferiore a filo della faccia superiore della scheda
    body -= bd.Pos(d["ol"] / 2 - WALL / 2, 0, d["board_top"]) * bd.Box(
        WALL + 2, PORT_W, PORT_H, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    # finestre per i denti di scatto, una per lato lungo
    win_z0 = d["snap_z0"] - WIN_PLAY
    win_h = d["hook_top"] + 0.1 - win_z0
    for s in (1, -1):
        body -= bd.Pos(0, s * (d["ow"] / 2 - WALL / 2), win_z0) * bd.Box(
            SNAP_W + 2 * WIN_PLAY, WALL + 2, win_h, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    body.label = "base"
    body.color = "#3d7ea6"
    return body


def lid_assembled(d):
    """Coperchio nella posizione di montaggio (faccia inferiore a z = base_h)."""
    z = d["base_h"]
    plate = bd.Pos(0, 0, z) * bd.extrude(rounded(d["ol"], d["ow"], CORNER_R), LID_T)
    if CHAMFER > 0:
        plate = bd.chamfer(plate.edges().group_by(bd.Axis.Z)[-1], CHAMFER)
    # bordo di centraggio
    lo_l, lo_w = d["il"] - 2 * LIP_GAP, d["iw"] - 2 * LIP_GAP
    lo_r = CORNER_R - WALL - LIP_GAP
    lip = bd.extrude(rounded(lo_l, lo_w, lo_r), LIP_H) - bd.extrude(
        rounded(lo_l - 2 * LIP_T, lo_w - 2 * LIP_T, lo_r - LIP_T), LIP_H)
    lip = bd.Pos(0, 0, z - LIP_H) * lip
    # interruzioni del bordo: ai bracci a scatto e davanti all'apertura
    lip -= bd.Pos(0, 0, z - LIP_H - 1) * bd.Box(SNAP_W + 2, d["ow"], LIP_H + 1,
                                                 align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    lip -= bd.Pos(d["ol"] / 2, 0, z - LIP_H - 1) * bd.Box(10, PORT_W, LIP_H + 1,
                                                          align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    lid = plate + lip
    # bracci a scatto
    yi = d["iw"] / 2 - LIP_GAP              # faccia esterna del braccio
    z0, p = d["snap_z0"], d["hook_p"]
    for s in (1, -1):
        arm = bd.Pos(0, s * (yi - SNAP_T / 2), z0) * bd.Box(
            SNAP_W, SNAP_T, z - z0 + 0.01, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
        prof = bd.Polygon((yi - 0.01, z0), (yi + p, z0 + p), (yi + p, z0 + p + SNAP_FLAT),
                          (yi - 0.01, z0 + p + SNAP_FLAT), align=None)
        hook = bd.extrude(bd.Plane.YZ * prof, SNAP_W / 2, both=True)
        if s < 0:
            hook = bd.mirror(hook, bd.Plane.XZ)
        lid += arm + hook
    # feritoie di ventilazione
    for k in range(VENT_N):
        x = (k - (VENT_N - 1) / 2) * VENT_PITCH
        lid -= bd.Pos(x, 0, z - 1) * bd.Box(VENT_W, VENT_L, LID_T + 2,
                                            align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    return lid


def lid_print(d):
    """Coperchio capovolto: faccia esterna sul piatto (z = 0)."""
    lid = lid_assembled(d)
    top = d["base_h"] + LID_T
    lid = bd.Pos(0, 0, top) * (bd.Rot(180, 0, 0) * lid)
    lid.label = "coperchio"
    lid.color = "#e0a040"
    return lid


def assembly_body(d):
    base = base_body(d)
    lid = lid_assembled(d)
    lid.label = "coperchio"
    lid.color = "#e0a040"
    return bd.Compound(children=[base, lid], label="assieme")


@model
def base():
    return base_body(dims(**PI_ZERO))


@model
def coperchio():
    return lid_print(dims(**PI_ZERO))


@model
def assieme():
    return assembly_body(dims(**PI_ZERO))


@model
def base_pi4():
    return base_body(dims(**PI_4))


@model
def coperchio_pi4():
    return lid_print(dims(**PI_4))


@model
def assieme_pi4():
    return assembly_body(dims(**PI_4))


if __name__ == "__main__":
    base()
    coperchio()
    assieme()
    base_pi4()
    coperchio_pi4()
    assieme_pi4()
