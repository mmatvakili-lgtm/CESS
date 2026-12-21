"""Single place for every path. Nothing else in the repo hard-codes a path."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FONT_BOLD = ROOT / "brand/fonts/Vazirmatn-Bold.ttf"
FONT_REGULAR = ROOT / "brand/fonts/Vazirmatn-Regular.ttf"
FONT_DISPLAY = ROOT / "brand/fonts/Lalezar-Regular.ttf"
LOGO = ROOT / "brand/assets/logo.png"                 # association logo (required)
IG_WHITE = ROOT / "brand/assets/instagram_white.png"  # optional, see brand/assets/README.md
IG_COLOR = ROOT / "brand/assets/instagram_color.png"  # optional
OUT = ROOT / "outputs"
CACHE = ROOT / ".cache"
