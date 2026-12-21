# گذاشتن این پروژه توی گیت‌هاب (مخزن CESS)

مخزن: https://github.com/mmatvakili-lgtm/CESS

## راه ۱ — بدون نصب هیچ برنامه (ساده‌ترین)
1. فایل `cess-reels.zip` رو **Extract/باز** کن. یک پوشه‌ی `cess-reels` می‌سازه.
2. وارد صفحه‌ی مخزن توی گیت‌هاب شو (با اکانت خودت لاگین باش).
3. اگه مخزن خالیه: لینک **uploading an existing file** رو بزن. اگه نه: **Add file ← Upload files**.
4. **محتوای داخل** پوشه‌ی `cess-reels` رو انتخاب کن (نه خود پوشه)، یعنی پوشه‌های `brand`, `engine`, `episodes`, `tools`, `docs`, `outputs` و فایل‌های `README.md`, `CLAUDE.md`, `AGENTS.md`, `STATE.md`, `CHANGELOG.md`, `LICENSES.md`, `Makefile`, `requirements.txt`, `.gitignore`. بکش و توی صفحه رها کن.
   - فایل‌های نقطه‌دار مثل `.gitignore` توی مک و ویندوز پنهان‌اند. توی مک با `Cmd+Shift+.` و توی ویندوز با «Hidden items» نمایششون بده.
   - هر بار آپلود تا ۱۰۰ فایل. این پروژه حدود ۴۲ فایله، پس یک‌جا میره.
5. پایین صفحه توی کادر **Commit changes** بنویس: `اولین نسخه‌ی پروژه` و دکمه‌ی سبز **Commit changes** رو بزن.

## راه ۲ — GitHub Desktop (برای کارهای بعدی راحت‌تره)
1. برنامه‌ی **GitHub Desktop** رو نصب کن و لاگین شو.
2. **File ← Clone repository ← CESS** رو انتخاب کن و مسیر پوشه رو مشخص کن.
3. محتوای پوشه‌ی `cess-reels` رو داخل پوشه‌ی کلون‌شده کپی کن.
4. توی GitHub Desktop پایین چپ یک پیام بنویس، **Commit to main** بزن، بعد **Push origin**.
بعد از اون هر تغییر = Commit + Push.

## راه ۳ — ترمینال (git)
```
git clone https://github.com/mmatvakili-lgtm/CESS.git
cp -r cess-reels/. CESS/          (ویندوز: robocopy cess-reels CESS /E)
cd CESS
git add -A
git commit -m "initial version"
git push
```

## بعد از آپلود
- فایل‌های `instagram_white.png` و `instagram_color.png` رو فقط روی سیستم خودت توی `brand/assets/` بذار؛ توی گیت نمی‌رن (در `.gitignore` هستن).
- ویدیوها (`outputs/`) توی گیت نمیرن. برای نگه‌داری نسخه‌های نهایی از بخش **Releases** مخزن استفاده کن.
- برای وصل کردن به Claude: توی پروژه‌ی Cess ← بخش دانش پروژه ← **+ ← GitHub** ← مخزن CESS ← فایل‌های مهم (`CLAUDE.md`, `STATE.md`, `brand/`, `docs/`, `episodes/*/episode.py`) ← **Sync now**. توی یک چت **جدید** باز کن.
