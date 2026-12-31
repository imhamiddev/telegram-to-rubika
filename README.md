<div align="center">

<img src="assets/banner.webp" alt="ربات دانلودر تلگرام به روبیکا" width="100%">

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-111111?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Telegram-Bot-111111?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram Bot">
  <img src="https://img.shields.io/badge/Encryption-AES--256-111111?style=for-the-badge" alt="AES-256">
  <img src="https://img.shields.io/badge/yt--dlp-supported-111111?style=for-the-badge&logo=youtube&logoColor=white" alt="yt-dlp">
  <img src="https://img.shields.io/badge/Tests-pytest-111111?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-111111?style=for-the-badge" alt="MIT License"></a>
</p>

<p>
  <a href="#how">چطور کار می‌کنه</a> ·
  <a href="#features">امکانات</a> ·
  <a href="#demo">دمو</a> ·
  <a href="#links">دانلود از لینک</a> ·
  <a href="#modes">حالت‌های ارسال</a> ·
  <a href="#security">امنیت</a> ·
  <a href="#recovery">بازیابی</a> ·
  <a href="#stats">آمار</a> ·
  <a href="#install">نصب</a> ·
  <a href="#architecture">معماری</a> ·
  <a href="#help">عیب‌یابی</a>
</p>

</div>

<div dir="rtl">

یک ربات تلگرام پیشرفته که **فایل‌ها رو از تلگرام می‌گیره و خودکار به روبیکا می‌فرسته**. از لینک مستقیم و پلتفرم‌های ویدیویی/عکسی مثل یوتیوب، اینستاگرام، توییتر/X و تیک‌تاک هم دانلود می‌کنه، فایل‌های بزرگ رو تکه‌تکه می‌کنه و اگه بخوای با رمز AES-256 محافظتشون می‌کنه.

---

<a id="how"></a>

## 🧭 چطور کار می‌کنه

<p align="center">
  <img src="assets/how-it-works.svg" alt="مسیر فایل‌ها از تلگرام به ربات و از ربات به روبیکا" width="100%">
</p>

۱. **بفرست:** فایل یا لینک رو برای ربات بفرست. چند فایل رو هم می‌تونی پشت‌سر‌هم فوروارد کنی؛ ربات ۵ ثانیه صبر می‌کنه تا همه رو جمع کنه.

۲. **دانلود:** ربات دانلود می‌کنه و درصد، سرعت و حجم رو زنده نشون می‌ده.

۳. **انتخاب حالت:** معمولی، زیپ یا زیپ + رمز.

۴. **دریافت:** فایل‌ها توی «پیام‌های ذخیره‌شده»ی روبیکات می‌رسن؛ با کپشن تاریخ شمسی (و رمز و شماره‌ی پارت، اگه لازم باشه).

---

<a id="features"></a>

## ✨ امکانات

<p align="center">
  <img src="assets/features.webp" alt="امکانات ربات: دانلود، لینک، انتخاب کیفیت، زیپ رمزدار، تقسیم فایل، نوار پیشرفت، تاریخ شمسی" width="100%">
</p>

| | امکان | توضیح |
|:-:|---|---|
| 📥 | **دریافت فایل از تلگرام** | فایل رو به ربات بده تا مستقیم به روبیکات برسه؛ حتی بالای ۲۰MB (بدون محدودیت Bot API) |
| 🔗 | **دانلود از لینک** | یوتیوب، اینستاگرام، توییتر/X، تیک‌تاک، فیسبوک و لینک مستقیم؛ با دو موتور `yt-dlp` (ویدیو) و `gallery-dl` (عکس/گالری/کاروسل) |
| 🎞️ | **انتخاب کیفیت** | برای سایت‌های ویدیویی: تا ۵ کیفیت (مثلاً 1080p، 720p، 360p) با صدای ادغام‌شده، یا فقط صدا (MP3) |
| ❌ | **لغو واقعی** | دکمه‌ی لغو و `/cancel` می‌تونن دانلود، ساخت آرشیو و آپلود فعال رو متوقف کنن |
| 📦 | **ارسال فشرده** | معمولی، زیپ (7z) یا زیپ رمزدار |
| ✂️ | **تقسیم فایل‌های بزرگ** | در حالت زیپ یا زیپ + رمز، اگر حجم کل فایل‌ها حداقل ۱۰۰MB باشه، آرشیو به پارت‌های ۹۵MB تقسیم می‌شه |
| 📊 | **نوار پیشرفت زنده** | درصد، سرعت و حجم موقع دانلود در صورت دسترسی، و وضعیت صف موقع ارسال |
| 🗓️ | **تاریخ شمسی** | کپشن فایل‌ها با تاریخ و ساعت فارسی |
| 🔒 | **دسترسی محدود** | فقط یک کاربر مشخص (خودت) می‌تونه استفاده کنه |
| 📈 | **آمار** | گزارش دانلودها، ارسال‌ها و آرشیوها |
| 🔄 | **بازیابی بعد از ری‌استارت** | اگه وضعیت روی دیسک ثبت شده باشه و فایل‌های باقی‌مونده موجود باشن، می‌تونی ارسال رو ادامه بدی |

---

<a id="demo"></a>

## 🎬 دمو

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="assets/shot-start.webp" width="240" alt="صفحه‌ی شروع ربات با دکمه‌های دانلود از لینک و وضعیت ربات"><br>
      <sub><b>شروع</b> — با <code>/start</code> دکمه‌های اصلی میاد</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/shot-progress.webp" width="240" alt="نوار پیشرفت زنده‌ی دانلود چند فایل"><br>
      <sub><b>دانلود</b> — نوار پیشرفت زنده برای هر فایل</sub>
    </td>
  </tr>
</table>

---

<a id="links"></a>

## 🔗 دانلود از لینک

<p align="center">
  <img src="assets/download-quality.webp" alt="لینک ویدیو و انتخاب کیفیت 360p تا 4K" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/YouTube-111111?style=flat-square&logo=youtube&logoColor=white" alt="YouTube">
  <img src="https://img.shields.io/badge/Instagram-111111?style=flat-square&logo=instagram&logoColor=white" alt="Instagram">
  <img src="https://img.shields.io/badge/TikTok-111111?style=flat-square&logo=tiktok&logoColor=white" alt="TikTok">
  <img src="https://img.shields.io/badge/X%20%2F%20Twitter-111111?style=flat-square&logo=x&logoColor=white" alt="X / Twitter">
  <img src="https://img.shields.io/badge/Facebook-111111?style=flat-square&logo=facebook&logoColor=white" alt="Facebook">
  <img src="https://img.shields.io/badge/Direct%20Link-111111?style=flat-square" alt="Direct Link">
</p>

دکمه‌ی **«🔗 دانلود از لینک»** رو بزن و لینک رو بفرست. ربات خودش تشخیص می‌ده چه نوعیه:

- **لینک مستقیم فایل:** فوراً دانلود می‌شه (تا سقف `MAX_SIZE_MB`) و پیشرفتش نشون داده می‌شه.
- **صفحه‌ی ویدیو:** اطلاعات ویدیو (عنوان و مدت) با `yt-dlp` خونده می‌شه و لیست کیفیت‌ها با حجم تقریبی میاد؛ یکی رو انتخاب کن. هر کیفیت بهترین ویدیو تا اون ارتفاع **به‌علاوه‌ی بهترین صدا** رو ادغام می‌کنه (H.264/AAC ترجیح داده می‌شه).
- **پست عکس‌دار / کاروسل / توییت چندعکسه / پین:** اگه `yt-dlp` ویدیویی پیدا نکنه، خودکار `gallery-dl` وارد می‌شه و همه‌ی عکس/ویدیوهای پست رو (تا `GALLERY_MAX_FILES` فایل) می‌گیره. سایت‌هایی مثل Pixiv، Flickr، DeviantArt، Tumblr و Imgur مستقیم با `gallery-dl` شروع می‌کنن.
- **بدون دکمه هم کار می‌کنه:** هر پیامی که توش لینک باشه تشخیص داده می‌شه.

| دستور | کار |
|---|---|
| `/cancel` | هر دانلود/ارسال در حال اجرا رو متوقف و فایل‌های موقت رو پاک می‌کنه |
| `/update` | `yt-dlp` و `gallery-dl` رو به آخرین نسخه می‌رسونه (سایت‌ها مدام تغییر می‌کنن؛ اگه یه سایت از کار افتاد اول این رو بزن) |

> 🍪 **اینستاگرام و یوتیوب:** برای محتوای خصوصی/سنی‌دار یا وقتی یوتیوب می‌گه «Sign in to confirm you're not a bot»، کوکی مرورگرت رو با فرمت Netscape (مثلاً با افزونه‌ی «Get cookies.txt LOCALLY») صادر کن و مسیرش رو توی `COOKIES_FILE` بذار. هر دو موتور ازش استفاده می‌کنن.
>
> ▶️ **یوتیوب نیاز به JS runtime داره:** `yt-dlp` برای حل چالش یوتیوب باید یه runtime جاوااسکریپت (**deno** پیشنهادی، یا **node**) روی سرور داشته باشه؛ بدونش ممکنه بعضی کیفیت‌ها نیان یا ویدیو «در دسترس نیست» بشه. بسته‌ی `yt-dlp-ejs` همراه `yt-dlp[default]` نصب می‌شه.

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/shot-quality.webp" width="240" alt="انتخاب کیفیت ویدیو بعد از ارسال لینک یوتیوب"><br>
      <sub>لینک رو بفرست، کیفیت رو انتخاب کن</sub>
    </td>
  </tr>
</table>

---

<a id="modes"></a>

## 📦 حالت‌های ارسال و تقسیم فایل

<p align="center">
  <img src="assets/archive-split.webp" alt="یک فایل یک‌گیگابایتی که قفل می‌شه و به پارت‌های 95 مگابایتی تقسیم می‌شه" width="100%">
</p>

بعد از این‌که فایل‌ها آماده شدن، ربات می‌پرسه چطور بفرسته:

| حالت | چی می‌شه | رمز | تقسیم به پارت |
|---|---|:-:|:-:|
| 📎 **معمولی** | هر فایل جدا و دست‌نخورده فرستاده می‌شه | ❌ | ❌ |
| 🗜 **زیپ** | همه‌ی فایل‌ها توی یک آرشیو 7z بسته می‌شن | ❌ | ✅ (از ۱۰۰MB به بالا) |
| 🛡 **زیپ + رمز** | آرشیو 7z با رمزنگاری AES-256 | ✅ (رمز ثابت `.env` یا رندوم ۱۴ کاراکتری) | ✅ (از ۱۰۰MB به بالا) |

```mermaid
flowchart TD
    A(["📥 فایل‌ها آماده‌ی ارسال"]) --> B{"حالت ارسال؟"}
    B -->|معمولی| C["هر فایل جدا و دست‌نخورده"]
    B -->|زیپ| D["آرشیو بدون رمز"]
    B -->|زیپ + رمز| E["آرشیو رمزدار با رمز ثابت یا تصادفی<br/>رمزنگاری AES-256"]
    D --> F{"حجم کل ۱۰۰ مگابایت<br/>یا بیشتره؟"}
    E --> F
    F -->|بله| G["✂️ تقسیم به پارت‌های<br/>۹۵ مگابایتی"]
    F -->|نه| H["یک آرشیو تکی"]
    C --> I["📤 ارسال به پیام‌های ذخیره‌شده‌ی روبیکا"]
    G --> I
    H --> I
    I --> J["⏳ مکث هوشمند بین ارسال‌ها"]
    J --> K(["✅ تموم شد"])
```

<table align="center">
  <tr>
    <td align="center" width="33%">
      <img src="assets/shot-modes.webp" width="220" alt="انتخاب حالت ارسال: معمولی، زیپ یا زیپ و رمز"><br>
      <sub><b>انتخاب حالت</b></sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/shot-parts.webp" width="220" alt="وضعیت ارسال پارت‌ها یکی‌یکی"><br>
      <sub><b>ارسال پارت به پارت</b></sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/shot-rubika.webp" width="220" alt="پارت‌ها در روبیکا همراه با تاریخ، رمز و شماره‌ی پارت"><br>
      <sub><b>نتیجه توی روبیکا</b></sub>
    </td>
  </tr>
</table>

> 💡 **باز کردن پارت‌ها:** همه‌ی پارت‌ها (‎`.7z.001`، ‎`.7z.002`، ...) رو توی یک پوشه بذار و فقط فایل ‎`.001` رو با [‎7-Zip‎](https://www.7-zip.org/) باز کن. اگه رمز رندوم باشه توی کپشن پیام روبیکا هست؛ اگه `ARCHIVE_PASSWORD` تنظیم کرده باشی همون رمز ثابته.

<details>
<summary><b>⏱️ مکث هوشمند و تلاش مجدد</b></summary>

<br>

بین ارسال هر فایل/پارت، ربات بر اساس حجم فایل بعدی مکث می‌کنه تا روبیکا محدودت نکنه:

| حجم فایل | مکث |
|:-:|:-:|
| کمتر از 10MB | 10 ثانیه |
| 10 تا 50MB | 30 ثانیه |
| 50 تا 100MB | 60 ثانیه |
| بالای 100MB | 120 ثانیه |

اگه ارسال یه فایل یا پارت خطا بده، ربات بین تلاش‌ها ۳۰ ثانیه صبر می‌کنه و بعد از ۱۵ تلاش ناموفق منتظر می‌مونه تا دوباره دستور ارسال بدی. برای توقف و پاک‌کردن صف، `/cancel` بزن. دکمه‌ی **لغو** زیر دانلود لینک فقط همون دانلود رو لغو می‌کنه و فایل‌های آماده‌ی قبلی رو نگه می‌داره.

</details>

---

<a id="security"></a>

## 🔒 امنیت

<p align="center">
  <img src="assets/security.webp" alt="کاربر مجاز، سپر امنیتی و رمز فایل در پیام" width="100%">
</p>

| | چی |
|:-:|---|
| 👤 | **فقط تو:** فقط `ALLOWED_USER_ID` اجازه‌ی استفاده داره. اگه این مقدار خالی بمونه، ربات دسترسی همه رو رد می‌کنه (fail-closed). |
| 🔑 | **دو حالت رمز:** اگه `ARCHIVE_PASSWORD` رو توی `.env` بذاری، همیشه همون رمز استفاده می‌شه و **توی کپشن روبیکا یا فایل وضعیت ثبت نمی‌شه**. اگه خالی بذاری، برای هر آرشیو یه رمز ۱۴ کاراکتری رندوم (`secrets`) ساخته می‌شه. |
| 💬 | **رمز رندوم توی کپشنه:** در حالت رندوم، رمز کنار فایل توی همون پیام روبیکا نوشته می‌شه؛ یعنی فقط برای سهولته و در برابر کسی که به چت دسترسی داره محافظتی نداره. برای امنیت واقعی از `ARCHIVE_PASSWORD` استفاده کن. |
| 🙈 | **اسم فایل‌ها داخل آرشیو هم رمزنگاری می‌شه** (`-mhe=on`)؛ بدون رمز حتی لیست فایل‌ها دیده نمی‌شه. |
| 🎲 | **نام یکتا:** هر دانلود مستقیم نام جداگانه داره، حتی اگه اسم فایل در دو لینک یکسان باشه. |
| 🧹 | **پاک‌سازی:** بعد از ارسال یا لغو، فایل‌ها از سرور حذف می‌شن. |
| 🙈 | **خطای امن:** ربات خطاهای قابل‌رفع مثل کمبود فضا رو توضیح می‌ده و برای خطاهای داخلی پیام عمومی می‌ده. لینک‌ها و مقادیر حساس شناخته‌شده در لاگ ماسک می‌شن. |

> ⚠️ فایل ‎`.env`، فایل‌های نشست تلگرام و روبیکا، کوکی‌ها و `active_sessions.json` (ممکنه شامل رمز آرشیو و مسیر فایل‌ها باشه) هرگز نباید commit بشن. همه‌شون توی ‎`.gitignore` هستن.

---

<a id="recovery"></a>

## 🔄 بازیابی بعد از ری‌استارت

<p align="center">
  <img src="assets/recovery.webp" alt="سرور ری‌استارت می‌شه و کار از روی فایل JSON بازیابی می‌شه" width="100%">
</p>

ربات پیشرفت صف رو در `active_sessions.json` ذخیره می‌کنه. بعد از ری‌استارت، فقط فایل‌های موجود در پوشهٔ دانلود خودش رو بازیابی می‌کنه. اگه صف قابل ادامه باشه، دکمه‌های جدید ارسال رو می‌فرسته و از اولین فایل یا پارت باقی‌مونده در وضعیت ذخیره‌شده ادامه می‌ده.

- اگه یک پارتِ باقی‌مونده پیدا نشه، ربات هشدار می‌ده و ارسال آرشیو رو متوقف می‌کنه.
- ربات قبل از حذف فایل‌های اصلی، آرشیو رو با 7-Zip بررسی و وضعیت جدید رو ذخیره می‌کنه. اگه یکی از این مراحل خطا بده، فایل‌های اصلی برای تلاش بعدی باقی می‌مونن.

```mermaid
stateDiagram-v2
    state "دریافت فایل‌ها" as Collecting
    state "آماده‌ی ارسال" as Ready
    state "در حال ارسال" as Sending
    state "کرش یا ری‌استارت" as Crashed
    state "بازیابی از دیسک" as Recovering

    [*] --> Collecting : اولین فایل
    Collecting --> Ready : تموم شد
    Ready --> Sending : انتخاب حالت ارسال
    Sending --> Sending : ثبت پیشرفت بعد از هر پارت
    Sending --> [*] : همه ارسال شد
    Sending --> Crashed : کرش
    Crashed --> Recovering : ربات دوباره بالا اومد
    Recovering --> Ready : فایل‌ها سالمن
    state "ارسال متوقف شد" as Incomplete
    Recovering --> Incomplete : پارت باقی‌مانده پیدا نشد
    Recovering --> [*] : صف فایل معمولی خالیه
```

> ℹ️ این مکانیزم «best-effort» هست؛ برای جلوگیری از گم شدن کار توی ری‌استارت‌های معمولیه، نه یه تضمین تراکنشی مثل دیتابیس.

---

<a id="stats"></a>

## 📈 آمار

<table align="center">
  <tr>
    <td align="center">
      <img src="assets/shot-stats.webp" width="260" alt="گزارش آمار دانلود، ارسال و آرشیو برای امروز، ۷ روز و ۳۰ روز گذشته"><br>
      <sub>دکمه‌ی «📊 وضعیت ربات»</sub>
    </td>
  </tr>
</table>

با دکمه‌ی **«📊 وضعیت ربات»** می‌بینی که ربات آنلاینه یا نه، چند جلسه‌ی فعال داره و چقدر فضای موقت مصرف کرده. بعدش برای **امروز، ۷ روز و ۳۰ روز گذشته** تعداد و حجم دانلودها و ارسال‌ها و تعداد آرشیوها/پارت‌ها میاد. آمار توی یه دیتابیس SQLite (`bot_stats.db`) ذخیره می‌شه.

---

<a id="install"></a>

## 🚀 نصب و راه‌اندازی

<p align="center">
  <img src="assets/setup.webp" alt="سه مرحله: گرفتن API، تنظیم فایل env، اجرای ربات" width="100%">
</p>

### پیش‌نیازها

- Python 3.10 یا بالاتر
- **ffmpeg** (ادغام ویدیو و صدا و تبدیل به MP3) و **wget** (لینک مستقیم): `sudo apt install ffmpeg wget`
- برای یوتیوب: **deno** (یا node) — [راهنمای نصب](https://github.com/yt-dlp/yt-dlp/wiki/EJS)
- حساب تلگرام و یک ربات از [@BotFather](https://t.me/BotFather)
- `API_ID` و `API_HASH` از [my.telegram.org](https://my.telegram.org)
- حساب روبیکا
- ابزار **‎7-Zip‎** روی سرور (برای حالت‌های زیپ و زیپ + رمز): روی اوبونتو/دبیان `sudo apt install p7zip-full`

### ۱. کلون کردن پروژه

```bash
git clone https://github.com/imhamiddev/telegram-to-rubika.git
cd telegram-to-rubika/python-files
```

### ۲. نصب کتابخونه‌ها

```bash
pip install -r requirements.txt
```

### ۳. ساخت فایل ‎`.env`

```bash
cp .env.example .env
```

بعد مقدارها رو توی ‎`.env` پر کن. مقدارهای لازم:

```env
TELEGRAM_TOKEN=توکن_ربات_از_BotFather
TELEGRAM_API_ID=از_my.telegram.org
TELEGRAM_API_HASH=از_my.telegram.org
ALLOWED_USER_ID=آیدی_عددی_تلگرام_تو
```

> 💡 برای گرفتن `ALLOWED_USER_ID` به [@userinfobot](https://t.me/userinfobot) پیام بده.
> اگه برای گرفتن `API_ID` و `API_HASH` مشکل داشتی، توی تلگرام به [@imhamiddev](https://t.me/imhamiddev) پیام بده.

<details>
<summary><b>📋 جدول کامل متغیرهای ‎<code>.env</code></b></summary>

<br>

| متغیر | اجباری | پیش‌فرض | توضیح |
|---|:-:|:-:|---|
| `TELEGRAM_TOKEN` | ✅ | — | توکن ربات از @BotFather |
| `TELEGRAM_API_ID` | ✅ | — | از my.telegram.org (برای دانلود فایل‌های بزرگ) |
| `TELEGRAM_API_HASH` | ✅ | — | از my.telegram.org |
| `ALLOWED_USER_ID` | ✅ | `0` | آیدی عددی تو؛ اگه خالی یا `0` باشه، ربات همه رو رد می‌کنه |
| `TELEGRAM_PHONE` | ➖ | — | شماره با کد کشور (مثل `989123456789`)؛ فقط برای `tg_login.py` لازمه |
| `DOWNLOAD_DIR` | ➖ | ‎`./downloads` | مسیر پوشه‌ی دانلود موقت |
| `MAX_SIZE_MB` | ➖ | `2000` | حداکثر حجم مجاز هر فایل (مگابایت) |
| `SEVENZIP_BIN` | ➖ | خودکار | مسیر `7za`/`7z`، فقط اگه توی PATH یا مسیرهای رایج پیدا نشه |
| `ARCHIVE_PASSWORD` | ➖ | — | رمز ثابت برای «زیپ + رمز» (حداقل ۱۲ کاراکتر). اگه پر باشه **توی کپشن روبیکا نوشته نمی‌شه** و توی `active_sessions.json` هم ذخیره نمی‌شه؛ خالی = رمز رندوم توی کپشن |
| `MIN_FREE_MB` | ➖ | `300` | حداقل فضای خالی دیسک؛ کمتر از این، دانلود/آرشیو شروع نمی‌شه |
| `COOKIES_FILE` | ➖ | — | مسیر فایل کوکی Netscape برای اینستاگرام/یوتیوب (`yt-dlp` و `gallery-dl`) |
| `PROXY` | ➖ | — | پروکسی دانلودرها، مثل `socks5://127.0.0.1:1080` |
| `JS_RUNTIME` | ➖ | خودکار | رانتایم JS برای یوتیوب (مثل `node` یا `deno:/path/to/deno`)؛ خالی = تشخیص خودکار |
| `GALLERY_MAX_FILES` | ➖ | `20` | سقف تعداد فایل برای یک لینک گالری (جلوگیری از دانلود کل یک پروفایل) |

</details>

### ۴. لاگین روبیکا (فقط یک‌بار)

```bash
python login_setup.py
```

شماره‌ی روبیکات رو با کد کشور وارد کن (مثل `989123456789`) و بعد کد پیامکی رو بزن. یه فایل session ساخته می‌شه و دفعه‌های بعد نیازی به لاگین نیست.

### ۵. اجرا

```bash
python main.py
```

**اجرا در پس‌زمینه:**

```bash
nohup python main.py > nohup.log 2>&1 &
```

حالا توی تلگرام به ربات `/start` بده. 🎉

روی VPS می‌تونی ربات رو به‌صورت سرویس اجرا کنی. هاست اشتراکی باید پردازش دائمی پایتون و اتصال خروجی به تلگرام و روبیکا رو پشتیبانی کنه. فایل `passenger_wsgi.py` فقط صفحهٔ آزمایشی WSGI رو نمایش می‌ده و اجرای ربات از `main.py` انجام می‌شه.

<details>
<summary><b>⚙️ تنظیمات اختیاری</b></summary>

<br>

**مسیر دانلود:** به‌صورت پیش‌فرض پوشه‌ی `downloads` کنار فایل‌های پایتون ساخته می‌شه. اگه می‌خوای مسیر دیگه‌ای باشه (مثلاً هاستی که دیسک جدا داره):

```env
DOWNLOAD_DIR=/home/YOUR_USERNAME/downloads
```

**لاگین یوزراکانت تلگرام (`tg_login.py`):** برای کار عادی ربات لازم نیست. دانلود فایل‌های بزرگ با همون `TELEGRAM_TOKEN` و پروتکل Pyrogram انجام می‌شه و محدودیت ۲۰MB نسخه‌ی HTTP بات‌ها رو نداره. این اسکریپت فقط برای توسعه‌ی قابلیت‌هایی به درد می‌خوره که دسترسی سطح یوزراکانت (نه بات) می‌خوان؛ اگه نیازی نداری، رد شو.

</details>

<details>
<summary><b>📚 وابستگی‌ها</b></summary>

<br>

| کتابخونه | کاربرد |
|---|---|
| `python-telegram-bot` | ربات تلگرام |
| `pyrogram` + `tgcrypto` | دانلود فایل‌های بزرگ از تلگرام |
| `rubpy` | ارسال به روبیکا |
| `yt-dlp[default]` | دانلود ویدیو/صوت از یوتیوب، اینستاگرام و ... (به‌همراه `yt-dlp-ejs`) |
| `gallery-dl` | دانلود عکس/گالری/کاروسل از اینستاگرام، توییتر، پینترست، ردیت و ... |
| `jdatetime` | تاریخ شمسی |
| `python-dotenv` | خواندن فایل ‎`.env` |

به‌علاوه‌ی ابزارهای سیستمی (نه پکیج پایتون): **‎7-Zip‎** برای آرشیو و پارت‌ها، **ffmpeg** و **wget**، و برای یوتیوب **deno/node**.

> نسخه‌ی `python-telegram-bot` باید ‎**22.7 یا بالاتر** باشه؛ رنگ دکمه‌ها (`style`: آبی/سبز/قرمز) از همین نسخه به بعد پشتیبانی می‌شه و نسخه‌های قدیمی‌تر موقع ساخت دکمه خطا می‌دن.

</details>

---

<a id="architecture"></a>

## 🏗️ معماری

### ساختار فایل‌ها

```
telegram-to-rubika/
├── README.md
├── LICENSE
├── assets/                 # تصاویر و انیمیشن‌های همین صفحه (بهینه‌شده)
└── python-files/
    ├── main.py               # نقطه‌ی شروع برنامه و تنظیم لاگ
    ├── config.py             # خواندن تنظیمات محیطی
    ├── telegram_bot.py       # منطق اصلی ربات تلگرام
    ├── tg_client.py          # دانلود فایل‌های بزرگ از تلگرام
    ├── tg_login.py           # لاگین یک‌بار به اکانت تلگرام (اختیاری)
    ├── login_setup.py        # لاگین یک‌بار به حساب روبیکا
    ├── rubika_bot.py         # ابزارهای کمکی (رمز، نام رندوم، تاریخ شمسی)
    ├── downloader.py         # موتورهای دانلود: wget، yt-dlp، gallery-dl
    ├── stats.py              # ثبت و نمایش آمار
    ├── session_store.py      # ذخیره‌ی وضعیت کارها برای بازیابی
    ├── requirements.txt      # وابستگی‌های پایتون
    ├── requirements-dev.txt  # وابستگی‌های اجرای تست‌ها
    ├── pytest.ini            # تنظیمات تست‌ها
    ├── tests/                # تست‌های خودکار
    ├── .env.example          # نمونه‌ی تنظیمات محیطی
    └── passenger_wsgi.py     # صفحهٔ آزمایشی WSGI
```

### ارتباط ماژول‌ها

```mermaid
flowchart LR
    main["main.py"] --> bot["telegram_bot.py<br/>منطق اصلی"]
    main --> stats
    bot --> cfg["config.py"]
    bot --> dl["downloader.py<br/>yt-dlp، gallery-dl، wget"]
    bot --> tgc["tg_client.py<br/>Pyrogram"]
    bot --> rb["rubika_bot.py<br/>ابزارهای روبیکا"]
    bot --> stats["stats.py<br/>آمار SQLite"]
    bot --> ss["session_store.py<br/>active_sessions.json"]
    dl --> cfg
    tgc --> cfg
    tgc --> rb
    ss --> cfg
    tgc -.->|MTProto| TG[("Telegram")]
    bot -.->|rubpy| RB[("Rubika")]
```

### مسیر یک درخواست

```mermaid
sequenceDiagram
    autonumber
    actor U as شما
    participant B as ربات
    participant P as Pyrogram
    participant Z as 7z
    participant R as روبیکا

    U->>B: ارسال فایل
    alt حجم بیشتر از ۲۰ مگابایت
        B->>P: دانلود با MTProto
        P-->>B: فایل روی دیسک
    else حجم کمتر
        B->>B: دانلود با Bot API
    end
    B-->>U: نوار پیشرفت زنده
    U->>B: انتخاب حالت ارسال
    opt زیپ یا زیپ + رمز
        B->>Z: ساخت آرشیو و تقسیم به پارت‌های ۹۵ مگابایتی
        Z-->>B: پارت‌ها
    end
    loop برای هر فایل یا پارت
        B->>R: ارسال به پیام‌های ذخیره‌شده
        R-->>B: ✅
        B->>B: ثبت پیشرفت توی active_sessions.json
        B-->>U: به‌روزرسانی وضعیت و مکث هوشمند
    end
    B-->>U: ✅ همه ارسال شدن
```

---

<a id="help"></a>

## 🛠️ عیب‌یابی، تست و لایسنس

<p align="center">
  <img src="assets/troubleshoot.webp" alt="ذره‌بین، آچار و تیک تأیید برای عیب‌یابی" width="100%">
</p>

<details>
<summary><b>🛠️ عیب‌یابی</b></summary>

<br>

| خطا | راه‌حل |
|---|---|
| `ModuleNotFoundError` | دوباره `pip install -r requirements.txt` بزن |
| ربات جواب نمیده | `ALLOWED_USER_ID` رو چک کن (باید آیدی عددی باشه؛ خالی یا `0` یعنی همه رد می‌شن) |
| خطای session | فایل ‎`.session` رو پاک کن و دوباره لاگین کن |
| `PHONE_NUMBER_INVALID` | شماره رو با کد کشور وارد کن: `989...` |
| مسیر `DOWNLOAD_DIR` مشکل داره | مسیر رو چک کن و مطمئن شو ربات اجازه‌ی نوشتن داره (پوشه اگه نباشه خودکار ساخته می‌شه) |
| «ابزار 7za/7z روی سرور پیدا نشد» | `sudo apt install p7zip-full` بزن یا مسیرش رو توی `SEVENZIP_BIN` بذار |
| «فایل بزرگتر از ... MB هست» | مقدار `MAX_SIZE_MB` رو توی ‎`.env` بالاتر ببر |
| «یک عملیات دیگه در حال انجامه» | صبر کن تا تموم بشه یا `/cancel` بزن، بعد فایل رو دوباره بفرست |
| یوتیوب «not a bot» یا «video not available» | کوکی (`COOKIES_FILE`) بذار، `deno`/`node` نصب کن و `/update` بزن |
| اینستاگرام/توییتر خطا می‌ده | `/update` بزن؛ برای محتوای خصوصی `COOKIES_FILE` لازمه |
| «فضای دیسک سرور کافی نیست» | فضا آزاد کن یا `MIN_FREE_MB` رو کمتر کن |
| `TypeError ... style` موقع شروع/دکمه‌ها | `pip install -U "python-telegram-bot>=22.7,<23"` |
| «این دکمه منقضی شده» | از دکمه‌های آخرین پیام ربات یا پیام بازیابی بعد از ری‌استارت استفاده کن |
| ارسال وسط کار خطا داد | از دکمه‌های آخرین پیام دوباره ارسال رو شروع کن تا صف باقی‌مونده ادامه پیدا کنه |
| «آرشیو ناقصه» | یکی از پارت‌های باقی‌مونده در دسترس نیست. فایل‌ها رو بررسی کن یا با `/cancel` صف رو پاک کن و آرشیو رو دوباره بساز |
| دانلود لینک پیشرفت نمی‌کنه | دانلودرها بعد از حدود ۱۵ دقیقه بی‌پیشرفتی متوقف می‌شن. لینک و اتصال سرور رو بررسی کن و دوباره امتحان کن |

</details>

<details>
<summary><b>✅ تست‌های خودکار</b></summary>

<br>

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest
```

برای اجرای تست‌ها به توکن یا اتصال واقعی به تلگرام/روبیکا نیازی نیست. جزئیات بیشتر (چی تست شده، چی نشده و چرا) توی [`tests/README.md`](python-files/tests/README.md) هست.

</details>

<details>
<summary><b>📄 لایسنس</b></summary>

<br>

این پروژه تحت [لایسنس MIT](./LICENSE) منتشر شده؛ استفاده، تغییر و توزیع آزاد است.

</details>

</div>

<div align="center">

<sub>ساخته‌شده توسط <a href="https://t.me/imhamiddev">Hamid</a></sub>

<img src="assets/wave.svg" alt="" width="100%">

</div>
