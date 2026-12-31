<p align="center">
  <img src="assets/readme/01-hero.svg" alt="تلگرام به روبیکا، ربات شخصی انتقال فایل از تلگرام به روبیکا" width="100%">
</p>

<p align="center">
  <a href="#shared-hosting"><img src="assets/readme/button-hosting.svg" width="152" alt="راهنمای هاست اشتراکی"></a>
  <a href="#vps"><img src="assets/readme/button-vps.svg" width="152" alt="راهنمای نصب روی وی‌پی‌اس"></a>
  <a href="#setup"><img src="assets/readme/button-install.svg" width="152" alt="شروع نصب"></a>
</p>

<div dir="rtl">

# تلگرام به روبیکا

فایل یا لینک را به ربات تلگرام بفرستید و خروجی را در **پیام‌های ذخیره‌شدهٔ روبیکا** بگیرید. ربات روی سرور خودتان اجرا می‌شود و فقط شناسهٔ عددی تنظیم‌شده اجازهٔ استفاده دارد.

<img src="assets/readme/02-overview.svg" alt="دریافت فایل و لینک از تلگرام، آرشیو و تقسیم فایل، ادامهٔ ارسال در روبیکا" width="100%">

آرشیوهای ۱۰۰ مگابایت به بالا به پارت‌های ۹۵ مگابایتی تقسیم می‌شوند. ارسال پس از راه‌اندازی مجدد، در صورت سالم بودن فایل‌های صف ادامه پیدا می‌کند.

[رفع اشکال و تنظیمات](#troubleshooting)

<a id="setup"></a>

## راه‌اندازی

### ۱. آماده‌سازی محیط

به **Python 3.10 یا جدیدتر**، دسترسی ترمینال، اینترنت خروجی به تلگرام و روبیکا و فضای کافی برای فایل‌های موقت نیاز دارید. هنگام آرشیوسازی، هم فایل اصلی و هم خروجی مدتی روی دیسک می‌مانند.

روی VPS اوبونتو یا دبیان، ابزارها را نصب کنید. روی هاست اشتراکی، از ابزارهای موجود یا مسیرهایی که میزبان در اختیارتان قرار می‌دهد استفاده کنید.

</div>

```bash
sudo apt update
sudo apt install git python3 python3-venv wget ffmpeg p7zip-full
```

<div dir="rtl">

`wget` برای لینک مستقیم، `ffmpeg` برای ادغام ویدیو و صدا یا تبدیل به MP3 و `7z` برای آرشیو لازم است. برای دانلود از یوتیوب، [راهنمای محیط اجرای جاوااسکریپت yt-dlp](https://github.com/yt-dlp/yt-dlp/wiki/EJS) را ببینید.

دستورهای زیر را با حساب کاربری خودتان اجرا کنید. اگر Git روی هاست موجود نیست، سورس ZIP را از منوی **Code** در گیت‌هاب بگیرید، خارج از پوشهٔ عمومی وب استخراج کنید و از پوشهٔ `python-files` ادامه دهید.

</div>

```bash
git clone https://github.com/imhamiddev/telegram-to-rubika.git
cd telegram-to-rubika/python-files
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
umask 077
cp -n .env.example .env
chmod 600 .env
```

<div dir="rtl">

### ۲. تنظیم تلگرام و ورود به روبیکا

فایل `.env` را باز کنید و این چهار مقدار را وارد کنید.

| متغیر | از کجا بگیرم؟ |
| --- | --- |
| `TELEGRAM_TOKEN` | در [BotFather](https://t.me/BotFather) با دستور `/newbot` ربات بسازید و توکن را بردارید. |
| `ALLOWED_USER_ID` | شناسهٔ **عددی** حساب تلگرام خودتان، مثلاً از [userinfobot](https://t.me/userinfobot) |
| `TELEGRAM_API_ID` و `TELEGRAM_API_HASH` | در [my.telegram.org](https://my.telegram.org) وارد شوید و از بخش **API development tools** بگیرید. برای دریافت فایل‌های بزرگ لازم‌اند. |

در همان پوشهٔ `python-files` دستور ورود را اجرا کنید. شماره و کد ورود حساب روبیکا را در ترمینال وارد کنید. فایل نشست برای اجراهای بعدی در همین پوشه می‌ماند.

</div>

```bash
python login_setup.py
python main.py
```

<div dir="rtl">

### ۳. اولین ارسال

در گفت‌وگوی خصوصی ربات، `/start` بزنید و یک فایل کوچک بفرستید. پس از دانلود، **تموم شد** و سپس **معمولی** را انتخاب کنید. نتیجه را در **پیام‌های ذخیره‌شدهٔ روبیکا** بررسی کنید. برای توقف اجرای آزمایشی، در ترمینال `Ctrl+C` بزنید.

<a id="vps"></a>

## اجرای دائمی روی VPS

روی سرور دارای systemd، بعد از توقف اجرای آزمایشی مسیر مطلق پوشهٔ `python-files` را با `pwd` و نام کاربری را با `whoami` بگیرید. فایل `/etc/systemd/system/telegram-to-rubika.service` را با دسترسی مدیر بسازید و در نمونهٔ زیر، `YOUR_USER` و مسیرها را با مقادیر واقعی جایگزین کنید.

</div>

```ini
[Unit]
Description=Telegram to Rubika
After=network-online.target
Wants=network-online.target

[Service]
User=YOUR_USER
WorkingDirectory=/home/YOUR_USER/telegram-to-rubika/python-files
ExecStart=/home/YOUR_USER/telegram-to-rubika/python-files/.venv/bin/python main.py
UMask=0077
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now telegram-to-rubika
sudo journalctl -u telegram-to-rubika -n 50
```

<div dir="rtl">

<a id="shared-hosting"></a>

## اجرا روی هاست اشتراکی

هاست باید **ترمینال یا SSH، اتصال خروجی، امکان اجرای ابزارهای دانلود و اجازهٔ پردازش دائمی پس‌زمینه** داشته باشد. ربات با polling اجرا می‌شود و به دامنه یا وب‌هوک نیاز ندارد. `passenger_wsgi.py` فقط یک صفحهٔ آزمایشی نمایش می‌دهد و ربات را راه نمی‌اندازد. اگر میزبان پردازش را پس از خروج از ترمینال یا پس از مدتی می‌بندد، از مدیر پردازش ارائه‌دهنده یا VPS استفاده کنید.

پس از مراحل نصب و ورود، اگر میزبان اجرای پس‌زمینه را مجاز می‌داند، در پوشهٔ `python-files` اجرا کنید.

</div>

```bash
umask 077
nohup .venv/bin/python main.py > nohup.log 2>&1 &
echo $! > bot.pid
tail -n 50 nohup.log
```

<div dir="rtl">

`nohup` برای خروج از ترمینال است. اجرای مجدد بعد از ری‌استارت هاست به مدیر پردازش میزبان نیاز دارد. هر توکن را فقط در یک نسخهٔ فعال اجرا کنید.

<a id="troubleshooting"></a>

## رفع اشکال و تنظیمات

- **ربات جواب نمی‌دهد** — توکن، شناسهٔ عددی، دسترسی خروجی سرور و لاگ `bot.log` را بررسی کنید.
- **فایل در روبیکا نمی‌رسد** — با یک فایل کوچک امتحان کنید. اگر نشست روبیکا اعتبار ندارد، ربات را متوقف کنید و `python login_setup.py` را از همان پوشه اجرا کنید.
- **دانلود یا آرشیو متوقف می‌شود** — فضای خالی، محدودیت میزبان و وجود `wget`، `ffmpeg` یا `7z` را بررسی کنید. سقف پیش‌فرض فایل ۲۰۰۰ مگابایت است.
- **تنظیمات بیشتر** — قالب متغیرهای مسیر دانلود، حجم فایل، فضای آزاد، کوکی و پروکسی در [فایل نمونهٔ محیط](python-files/.env.example) آمده است. اگر `7z` در مسیر معمول پیدا نمی‌شود، مسیر کامل آن را با `SEVENZIP_BIN` تنظیم کنید.
- **حریم خصوصی** — پوشهٔ پروژه را خارج از مسیر عمومی وب نگه دارید. فایل `.env`، فایل‌های نشست، کوکی‌ها و فایل وضعیت بازیابی را منتشر نکنید. در حالت آرشیو رمزدار، رمز تصادفی همراه کپشن ارسال می‌شود. برای رساندن رمز از مسیر جداگانه، `ARCHIVE_PASSWORD` را تنظیم کنید.

مجوز [MIT](LICENSE)

</div>
