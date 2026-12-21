# CESS Reels — سریال «به زبون آدمیزاد»

مخزن ساخت ویدیوهای آموزشی انجمن علمی مهندسی کامپیوتر دانشگاه کاشان (`cess_uk`).
هدف: هر کس (یا هر هوش مصنوعی) بتونه از آخرین نسخه ادامه بده، بدون اینکه از صفر شروع کنه یا سبک عوض بشه.

## نصب (یک‌بار)
1. **Python 3.11 یا بالاتر** و **ffmpeg** رو نصب کن.
   - ویندوز: Python از python.org (تیک «Add to PATH»). ffmpeg: `winget install ffmpeg`.
   - مک: `brew install python ffmpeg`.
2. توی پوشه‌ی پروژه:
   ```
   python -m venv .venv
   .venv\Scripts\activate        (مک/لینوکس: source .venv/bin/activate)
   pip install -r requirements.txt
   python tools/cli.py doctor
   ```
   `doctor` باید «ALL GOOD» بده. اگه Raqm نبود، Pillow رو دوباره نصب کن: `pip install --upgrade --force-reinstall Pillow`.
3. دو فایل آیکون اینستاگرام رو طبق `brand/assets/README.md` بذار (اختیاریه ولی برای خروجی نهایی لازمه).

## دستورها
| کار | دستور |
|---|---|
| بررسی تداخل کادرها | `python tools/cli.py check ep02_phishing` |
| دیدن یک لحظه | `python tools/cli.py frame ep02_phishing --t 23.5` |
| چند لحظه کنار هم | `python tools/cli.py sheet ep02_phishing --times 3,10,20,30` |
| پیش‌نمایش سریع (نصف اندازه) | `python tools/cli.py render ep02_phishing --preview` |
| خروجی نهایی | `python tools/cli.py render ep02_phishing` |
| کاور | `python tools/cli.py cover ep02_phishing` |
| قسمت جدید از قالب (با تم جدید) | `python tools/cli.py new ep03_dns` |

فقط صحنه‌هایی که کدشون عوض شده دوباره رندر می‌شن (کش در `.cache/`). خروجی‌ها در `outputs/` (توی گیت نمی‌رن).

## ساختار
```
brand/      سبک مشترک (BRAND.md, tokens.json, فونت‌ها, لوگو)
engine/     موتور مشترک: رسم، انیمیشن، آیکون‌ها، صدا، و layout.py (سبک ثابت صفحه‌ی اول/کاور/لوگو)
episodes/   هر قسمت: episode.py (صحنه‌ها و زمان‌بندی)، figs.py (شخصیت‌ها)، script.md (متن گوینده)
tools/cli.py   همه‌ی دستورها
docs/       روش کار، پرامپت‌های آماده، لاگ بازخوردها
STATE.md    وضعیت فعلی پروژه (اول از همه بخون)
CLAUDE.md / AGENTS.md   دستور کار برای هوش مصنوعی‌ها
```

## کار با هوش مصنوعی
`docs/WORKFLOW.md` و `docs/PROMPTS.md` رو ببین. خلاصه: هر چت جدید فقط باید `CLAUDE.md` و `STATE.md` رو بخونه؛ رندر روی سیستم خودته.
