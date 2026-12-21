"""TEMPLATE for a new episode. Copy with:  python tools/cli.py new ep03_dns
Shared STYLE comes from engine/layout.py (do not change sizes/placement here).
You MUST choose a new THEME (colors, background, illustrations) that differs from earlier episodes — see docs/THEMES.md."""
from engine import layout as L
from engine.core import W, H, T, box, el, grad, paste, BOXES

# ---- 1) THEME: change every color below (this is a placeholder palette) ----
def bg(t):
    return grad((38, 22, 14), (92, 48, 20)).copy()
THEME = L.Theme(bg=bg, pill=(255, 200, 60), topic=(255, 120, 80), hook_hi=(120, 230, 190),
                bar_fill=(30, 16, 10), bar_edge=(150, 100, 70), flash=(255, 180, 90))

# ---- 2) TIMELINE (internal seconds). Real time = internal * WARP ----
NAME = "TEMPLATE"
EPISODE_LABEL = "قسمت N"
DUR = 24.0
WARP = 0.9
SEG = dict(s1=8, logo=21)
CUTS = (SEG["s1"], SEG["logo"])

# ---- 3) SCENES: one function per scene, every visible thing goes through el() ----
def s0(t):
    return L.first_page(THEME, t, EPISODE_LABEL, "عنوان", "جمله‌ی قلاب، خط اول", "جمله‌ی قلاب، خط دوم", "توضیح یک‌خطی")

def s1(t):
    im = bg(t); S = SEG["s1"]; E = SEG["logo"]
    el(im, "h", T("عنوان بخش", 72, THEME.text), 540, 420, t, S + .3, E)
    el(im, "r0", box(940, 200, 44, (60, 36, 24), THEME.pill, 5), 540, 700, t, S + 1.2, E, pop=True)
    el(im, "r0", T("اولین نکته", 56, THEME.text), 540, 700, t, S + 1.4, E)
    return im

def logo(t):
    return L.end_page(t, SEG["logo"])

SCENES = [("s0", s0), ("s1", s1), ("logo", logo)]
SCENE_BOUNDS = [("s0", 0.0, SEG["s1"]), ("s1", SEG["s1"], SEG["logo"]), ("logo", SEG["logo"], DUR)]
SILENT_FROM = SEG["logo"]
TRANSITION_TIMES = CUTS[:-1]
def manual_sounds(): return []   # extra effects: (time, "thud"|"click"|"sting"|"boom"|"flow")

def frame(real_t):
    t = real_t / WARP; im = SCENES_BY_T(t)(t)
    if t < SEG["logo"]:
        if t >= SEG["s1"]: L.header(im, THEME, EPISODE_LABEL)
        L.footer(im, THEME)
    L.cut_flash(im, THEME, t, CUTS, SEG["logo"])
    return im.convert("RGB")

def SCENES_BY_T(t):
    BOXES.clear()
    return logo if t >= SEG["logo"] else s1 if t >= SEG["s1"] else s0
def scene(t): return SCENES_BY_T(t)(t)
def cover():
    return L.cover(THEME, EPISODE_LABEL, "عنوان", "جمله‌ی قلاب، خط اول", "جمله‌ی قلاب، خط دوم")
