"""SHARED ART STYLE (same in every episode): sizes, order and position of the first page, the cover, the header/footer bars and the end page.
THEME (different in every episode): colors, background, illustrations/elements. Pass a Theme; never copy another episode's colors."""
from dataclasses import dataclass
from typing import Callable, Tuple
from PIL import Image
from engine.core import W, H, T, box, paste, el, clamp, IGW, IGC, LOGO

RGB = Tuple[int, int, int]

@dataclass
class Theme:
    bg: Callable                 # bg(t) -> RGBA image of size W x H. Each episode draws its own background.
    pill: RGB                    # episode pill / cover top pill color
    topic: RGB                   # big topic title color
    hook_hi: RGB                 # highlighted hook line
    text: RGB = (255, 255, 255)
    muted: RGB = (170, 176, 214)
    ink: RGB = (14, 18, 52)      # text on light pills
    bar_fill: RGB = (8, 10, 40)  # header / footer bar fill
    bar_edge: RGB = (90, 98, 170)
    flash: RGB = (130, 120, 255) # soft flash color on scene cuts

def fit(s, size, maxw, color, lal=True, d='rtl'):
    """Same size as the style asks for; only shrinks when the text would overflow the safe width."""
    while size > 40:
        sp = T(s, size, color, lal, d)
        if sp.width <= maxw: return sp
        size -= 4
    return T(s, size, color, lal, d)

SERIES = "به زبون آدمیزاد"
HANDLE = "cess_uk"

def pill(im, theme, text, size, bg, cx, cy, t, t0, t1):
    s = T(text, size, theme.ink); b = box(s.width + 90, int(size * 1.7), int(size * .85), bg)
    el(im, 'e', b, cx, cy, t, t0, t1, pop=True); el(im, 'e', s, cx, cy, t, t0, t1, pop=True)

def first_page(theme, t, episode_label, topic, hook1, hook2, sub, end=8):
    """Order and sizes are fixed: series 120 / episode pill 60 / topic 210 / hook 86+92 / sub 44."""
    im = theme.bg(t)
    el(im, 's', T(SERIES, 120, theme.text), 540, 500, t, .1, end)
    pill(im, theme, episode_label, 60, theme.pill, 540, 670, t, .7, end)
    el(im, 'h1', fit(topic, 210, 980, theme.topic), 540, 900, t, 1.5, end)
    el(im, 'k1', fit(hook1, 86, 980, theme.text), 540, 1150, t, 3.0, end); el(im, 'k2', fit(hook2, 92, 980, theme.hook_hi), 540, 1265, t, 3.8, end)
    el(im, 'k3', T(sub, 44, theme.muted, False), 540, 1430, t, 5.2, end)
    return im

def header(im, theme, episode_label):
    paste(im, box(620, 96, 48, theme.bar_fill + (235,), theme.bar_edge, 3), 540, 215)
    paste(im, T(f"{SERIES} | {episode_label}", 42, theme.text), 540, 215)

def footer(im, theme):
    paste(im, box(330, 84, 42, theme.bar_fill + (235,), theme.bar_edge, 3), 540, 1810)
    paste(im, IGW, 455, 1810); paste(im, T(HANDLE, 42, theme.text, False, 'ltr'), 572, 1810)

def cover(theme, episode_label, topic, hook1, hook2, visual=None, bg_t=2.0):
    """Fixed placement: top pill y=260 (58px) / topic y=640 (250px) / hook y=960 (92px) + y=1090 (98px) / visual zone y=1230-1730 (must stay above the footer, y<1760) / footer."""
    im = theme.bg(bg_t)
    paste(im, box(760, 110, 55, theme.pill), 540, 260); paste(im, T(f"{SERIES} | {episode_label}", 58, theme.ink), 540, 260)
    paste(im, fit(topic, 250, 980, theme.topic), 540, 640)
    paste(im, fit(hook1, 92, 980, theme.text), 540, 960); paste(im, fit(hook2, 98, 980, theme.hook_hi), 540, 1090)
    if visual: visual(im)
    footer(im, theme)
    return im.convert('RGB')

def end_page(t, start):
    """White page, original-color logo, IG icon + handle. No sound, no mascot."""
    im = Image.new('RGBA', (W, H), (255, 255, 255, 255))
    el(im, 'by', T('تهیه‌شده توسط', 56, (96, 104, 132), False), 540, 300, t, start + .1)
    el(im, 'lg', LOGO, 540, 875, t, start + .3)
    el(im, 'ig', IGC, 540, 1470, t, start + .8); el(im, 'nm', T(HANDLE, 60, (23, 28, 77), False, 'ltr'), 540, 1590, t, start + .9)
    return im

def cut_flash(im, theme, t, cuts, logo_t):
    for c in cuts:
        u = (t - c) / .3
        if -.5 < u < 1:
            a = 1 - abs(u) if u >= 0 else 1 + u / .5
            im.alpha_composite(Image.new('RGBA', (W, H), ((255, 255, 255) if c == logo_t else theme.flash) + (int(110 * clamp(a)),)))
    return im
