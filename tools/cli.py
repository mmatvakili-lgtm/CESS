#!/usr/bin/env python3
"""CESS reels command line.

  python tools/cli.py doctor
  python tools/cli.py new    ep03_dns                  # new episode from the template (pick NEW colors)
  python tools/cli.py check  ep02_phishing            # overlaps / off-screen elements
  python tools/cli.py timing ep02_phishing            # reading/narration pace per scene
  python tools/cli.py frame  ep02_phishing --t 23.5   # one frame -> outputs/frame.png
  python tools/cli.py sheet  ep02_phishing --times 3,10,20,30
  python tools/cli.py render ep02_phishing --preview  # fast half-size draft
  python tools/cli.py render ep02_phishing            # final 1080x1920
Only scenes whose code changed are re-rendered (cache in .cache/)."""
import argparse, hashlib, importlib, inspect, math, os, shutil, subprocess, sys, json
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from engine import paths  # noqa: E402

FPS = 30

def load(name):
    return importlib.import_module(f"episodes.{name}.episode")

def sha(*parts):
    h = hashlib.sha1()
    for p in parts: h.update(p if isinstance(p, bytes) else str(p).encode())
    return h.hexdigest()[:12]

def engine_hash():
    files = sorted((ROOT / "engine").glob("*.py")) + [ROOT / "brand/tokens.json"]
    return sha(*[f.read_bytes() for f in files if f.exists()], *[p.stat().st_size for p in (paths.FONT_BOLD, paths.FONT_REGULAR, paths.FONT_DISPLAY, paths.LOGO) if p.exists()])

def common_hash(ep):
    src = Path(inspect.getsourcefile(ep)).read_text(encoding="utf-8")
    for _, fn in ep.SCENES: src = src.replace(inspect.getsource(fn), "")
    figs = Path(inspect.getsourcefile(ep)).with_name("figs.py")
    return sha(src, figs.read_bytes() if figs.exists() else b"", engine_hash())

def scene_hash(ep, name, fn, extra=""):
    return sha(common_hash(ep), inspect.getsource(fn), json.dumps(ep.SEG, sort_keys=True), ep.WARP, name, extra)

def total_frames(ep): return int(ep.DUR * ep.WARP * FPS)

def frame_ranges(ep):
    out = []
    for n, a, b in ep.SCENE_BOUNDS:
        fa = math.ceil(a * ep.WARP * FPS - 1e-6); fb = min(math.ceil(b * ep.WARP * FPS - 1e-6), total_frames(ep))
        out.append((n, fa, fb))
    return out

# ---------------------------------------------------------------- commands
def cmd_doctor(a):
    ok = True
    from PIL import features
    print("raqm (Persian text shaping):", features.check("raqm")); ok &= bool(features.check("raqm"))
    ff = shutil.which("ffmpeg"); print("ffmpeg:", ff or "MISSING"); ok &= bool(ff)
    for p in (paths.FONT_BOLD, paths.FONT_REGULAR, paths.FONT_DISPLAY, paths.LOGO):
        print(("ok      " if p.exists() else "MISSING ") + str(p.relative_to(ROOT))); ok &= p.exists()
    for p in (paths.IG_WHITE, paths.IG_COLOR):
        print(("ok      " if p.exists() else "optional-missing ") + str(p.relative_to(ROOT)))
    print("\nALL GOOD" if ok else "\nFIX THE ITEMS ABOVE"); return 0 if ok else 1

def cmd_check(a):
    ep = load(a.episode); bad = {}
    for n in range(int(ep.DUR * 10)):
        t = n / 10; ep.BOXES.clear(); ep.scene(t); k = list(ep.BOXES)
        for i, g in enumerate(k):
            x = ep.BOXES[g]
            if x[0] < -2 or x[2] > ep.W + 2: bad.setdefault((g, "off-screen"), t)
            for h in k[i + 1:]:
                y = ep.BOXES[h]; ow = min(x[2], y[2]) - max(x[0], y[0]); oh = min(x[3], y[3]) - max(x[1], y[1])
                if ow > 3 and oh > 3: bad.setdefault((g, h), (round(t, 1), int(ow), int(oh)))
    print("no overlaps / off-screen elements" if not bad else "PROBLEMS (internal time):"); [print(" ", k, v) for k, v in bad.items()]
    return 1 if bad else 0

def cmd_frame(a):
    ep = load(a.episode); out = paths.OUT / "frame.png"; paths.OUT.mkdir(exist_ok=True)
    ep.frame(a.t).save(out); print(out)

def cmd_sheet(a):
    from PIL import Image
    ep = load(a.episode); ts = [float(x) for x in a.times.split(",")]; paths.OUT.mkdir(exist_ok=True)
    sh = Image.new("RGB", (2172, 642 * ((len(ts) + 5) // 6)), "black")
    for i, t in enumerate(ts): sh.paste(ep.frame(t).resize((360, 640)), ((i % 6) * 362, (i // 6) * 642))
    out = paths.OUT / "sheet.png"; sh.save(out); print(out)

def cmd_new(a):
    src = ROOT / "episodes/_template"; dst = ROOT / "episodes" / a.name
    if dst.exists(): print("already exists:", dst); return 1
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
    f = dst / "episode.py"; f.write_text(f.read_text(encoding="utf-8").replace('NAME = "TEMPLATE"', f'NAME = "{a.name}"'), encoding="utf-8")
    print("created", dst, "\nnext: edit THEME (new colors!), texts and timeline; see docs/THEMES.md"); return 0

def _words(s): return len([w for w in s.replace('|', ' ').split() if w.strip()])

def cmd_timing(a):
    """Per scene: how long, how many words are on screen, gaps between consecutive elements, and (if script.md exists)
    whether the narration fits. Narration is a CONDENSED explanation, not a reading of the screen text."""
    import re
    from engine import core
    ep = load(a.episode); W_ = ep.WARP
    script = Path(inspect.getsourcefile(ep)).with_name("script.md"); blocks = {}
    if script.exists():
        for m in re.finditer(r"\*\*(\d+):(\d+)[–-](\d+):(\d+)[^*]*\*\*\s*\n(.*?)(?=\n\*\*|\Z)", script.read_text(encoding="utf-8"), re.S):
            a0 = int(m[1]) * 60 + int(m[2]); b0 = int(m[3]) * 60 + int(m[4]); blocks[(a0, b0)] = _words(m[5])
    print(f"{'scene':6} {'real s':>7} {'screen words':>12} {'max gap':>8} {'min gap':>8}   notes  (gap = seconds between beats of new content)")
    bad = 0
    for (n, fn), (_, a0, b0) in zip(ep.SCENES, ep.SCENE_BOUNDS):
        evs = scene_events(ep, n, fn, a0, b0); times = sorted({e[0] for e in evs}); beats = []
        for x in times:                       # elements appearing within 1 s of each other = one "beat"
            if not beats or x - beats[-1] > 1.0: beats.append(x)
        gaps = [round((y - x) * W_, 1) for x, y in zip(beats, beats[1:])]
        core.TEXTS.clear(); t = a0
        while t < b0: ep.scene(t); t += .5
        words = sum(_words(x) for v in core.TEXTS.values() for x in v)
        notes = []
        if gaps and max(gaps) > 6.0: notes.append("gap > 6 s (long dead air for the narrator)")
        if words / max((b0 - a0) * W_, .1) > 4.5: notes.append("too much on-screen text for the time")
        dur = (b0 - a0) * W_
        for (x0, x1), nw in blocks.items():
            if x0 * 1.0 <= a0 * W_ + 1.5 and x1 >= b0 * W_ - 1.5:
                rate = nw / dur; notes.append(f"narration {nw} words = {rate:.1f}/s" + ("  TOO FAST" if rate > 2.3 else "  too sparse" if rate < .7 and dur > 5 else ""))
        bad += any("TOO" in x or "gap" in x or "too much" in x for x in notes)
        print(f"{n:6} {dur:7.1f} {words:12d} {max(gaps) if gaps else 0:8.1f} {min(gaps) if gaps else 0:8.1f}   {'; '.join(notes)}")
    return 1 if bad else 0

def cmd_cover(a):
    ep = load(a.episode); paths.OUT.mkdir(exist_ok=True); out = paths.OUT / f"{ep.NAME}_cover.png"; ep.cover().save(out); print(out)

def scene_events(ep, name, fn, a, b):
    """Dry pass: when does each element first become visible? (used for per-element sound)"""
    cache = paths.CACHE / ep.NAME / f"events_{name}_{scene_hash(ep, name, fn)}.json"
    if cache.exists(): return json.loads(cache.read_text())
    from engine import core
    ev, prev = [], set(); step = 2 / FPS
    def state(t):
        core.ACTIVE.clear(); ep.scene(t); return {(name, k): v for k, v in core.ACTIVE.items()}
    if a > 0: prev = set(state(a - step))
    t = a
    while t < b:
        cur = state(t)
        for key, v in cur.items():
            if key not in prev: ev.append((round(t, 3), str(key[1]), v[0], v[1], round(v[2], 3)))
        prev = set(cur); t += step
    cache.parent.mkdir(parents=True, exist_ok=True); cache.write_text(json.dumps(ev)); return ev

def build_audio(ep, path):
    from engine import sound
    events = []
    for (n, fn), (_, a, b) in zip(ep.SCENES, ep.SCENE_BOUNDS):
        events += scene_events(ep, n, fn, a, b)
    sound.build(events, ep.manual_sounds(), ep.TRANSITION_TIMES, ep.SILENT_FROM, ep.WARP, ep.DUR, path)

def cmd_audio(a):
    ep = load(a.episode); paths.OUT.mkdir(exist_ok=True); out = paths.OUT / f"{ep.NAME}.wav"; build_audio(ep, out); print(out)

def render_seg(job):
    name, fa, fb, preview, out = job
    ep = load(name); W, H = 1080, 1920
    size = "540x960" if preview else "1080x1920"; step = 2 if preview else 1
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", size, "-r", str(FPS // step), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "24" if preview else "19", "-pix_fmt", "yuv420p", str(out)], stdin=subprocess.PIPE)
    for i in range(fa, fb, step):
        im = ep.frame(i / FPS)
        if preview: im = im.resize((540, 960))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); return out

def cmd_render(a):
    ep = load(a.episode); paths.OUT.mkdir(exist_ok=True); tag = "preview" if a.preview else "final"
    cdir = paths.CACHE / ep.NAME; cdir.mkdir(parents=True, exist_ok=True)
    jobs, segs = [], []
    for (n, fn), (_, fa, fb) in zip(ep.SCENES, frame_ranges(ep)):
        if fb <= fa: continue
        out = cdir / f"{tag}_{n}_{scene_hash(ep, n, fn, f'{fa}-{fb}-{tag}')}.mp4"; segs.append(out)
        if a.no_cache or not out.exists(): jobs.append((ep.NAME, fa, fb, a.preview, out))
    print(f"{len(segs) - len(jobs)} scenes from cache, {len(jobs)} to render")
    if jobs:
        with Pool(min(a.jobs, len(jobs))) as pool:
            for o in pool.imap_unordered(render_seg, jobs): print("  rendered", Path(o).name)
    wav = cdir / "audio.wav"; build_audio(ep, wav)
    lst = cdir / "concat.txt"; lst.write_text("".join(f"file '{s.as_posix()}'\n" for s in segs))
    final = paths.OUT / (f"{ep.NAME}_preview.mp4" if a.preview else f"{ep.NAME}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(wav), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(final)], check=True)
    r = subprocess.run(["ffmpeg", "-i", str(final), "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    print([l.strip() for l in r.splitlines() if "max_volume" in l or "mean_volume" in l])
    print("DONE ->", final)

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor"); sub.add_parser("new").add_argument("name")
    for c in ("check", "audio", "cover", "timing"): sub.add_parser(c).add_argument("episode")
    f = sub.add_parser("frame"); f.add_argument("episode"); f.add_argument("--t", type=float, required=True)
    s = sub.add_parser("sheet"); s.add_argument("episode"); s.add_argument("--times", required=True)
    r = sub.add_parser("render"); r.add_argument("episode"); r.add_argument("--preview", action="store_true"); r.add_argument("--no-cache", action="store_true"); r.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    a = ap.parse_args(); sys.exit(globals()["cmd_" + a.cmd](a) or 0)

if __name__ == "__main__":
    main()
