# Persian Customer Review Sentiment Analysis

[English](#english) | [فارسی](#fa)

<a id="english"></a>
## English

Persian reviews → optional Tesseract OCR → GoogleTranslator → pretrained DistilBERT SST-2 → binary label and model score.

This is a refactored educational prototype using pretrained models; no model training or production deployment is claimed.

### Installation (each repository separately)
Use 64-bit Python 3.11 (recommended baseline, not a tested compatibility guarantee), Git optionally, and internet access. Download this repository using **Code → Download ZIP**, extract it, then open a terminal in the folder containing `requirements.txt`. Do not run from inside the ZIP.

Windows PowerShell:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
If activation is blocked, use `.\.venv\Scripts\python.exe` instead of `python` in every command, without changing execution policy.

Linux / macOS:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
On Debian/Ubuntu install the matching Python venv package if needed. Check `python --version` and `python -m pip --version` if imports fail. Dependencies are compatibility ranges, not an experimentally validated lockfile.

### Optional screenshot OCR — system installation
Text input does not require the Tesseract executable. Screenshot input requires Tesseract 5 and both `fas` and `eng` language files; pip alone cannot install the executable.

**Windows:** install Tesseract from the [UB Mannheim installer page](https://github.com/UB-Mannheim/tesseract/wiki) linked by the [official installation guide](https://tesseract-ocr.github.io/tessdoc/Installation). Select English and Persian if offered. Otherwise download [fas.traineddata](https://github.com/tesseract-ocr/tessdata/raw/main/fas.traineddata) and [eng.traineddata](https://github.com/tesseract-ocr/tessdata/raw/main/eng.traineddata) and place the missing files in `C:\Program Files\Tesseract-OCR\tessdata\` (administrator permission may be needed). Ensure downloads are real traineddata files, not HTML.
```powershell
$env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"
& $env:TESSERACT_CMD --version
& $env:TESSERACT_CMD --list-langs
```
Adjust the path if installed elsewhere. This variable applies to the current PowerShell session; the program also checks the standard Windows location.

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install tesseract-ocr tesseract-ocr-fas tesseract-ocr-eng
```
**macOS (Homebrew):** `brew install tesseract tesseract-lang`.
On Linux/macOS run `tesseract --version` and `tesseract --list-langs`. Both `fas` and `eng` must appear. If using custom language data, point `TESSDATA_PREFIX` to the directory containing the traineddata files.


### Run
```bash
python app.py
```
Open the local URL printed by Gradio (usually http://127.0.0.1:7860). Keep the terminal running; Ctrl+C stops it. If the port is occupied, stop the other instance or use the URL actually printed. This is a local prototype, not a deployed public service.

### Test and usage
1. Enter `کیفیت عالی بود و از خریدم راضی هستم` without an image; expect positive sentiment (not guaranteed).
2. Try `اصلا راضی نیستم و محصول خراب بود`; expect negative sentiment.
3. Clear the text field, upload a cropped readable Persian screenshot and submit. Text takes priority if both inputs are supplied. Check extracted text and English translation before trusting the label. Limit one review to 4500 characters; model truncates long token sequences.
4. If OCR fails, check the executable and language packs above. If no text is found, crop to a single comment, use a sharper image, or enter text manually. Translation errors indicate external service/network issues; model errors may involve Hugging Face access, disk space or PyTorch. First inference downloads model weights; CPU is supported but can be slower.
Translation sends review text to a third party: use synthetic or anonymized comments. Binary sentiment is not the same as purchase recommendation, and mixed/neutral opinions may be misclassified. A single saved negative prediction near 99% is confidence, not accuracy.

### Repository layout
- `app.py` — application entry point and pipeline
- `requirements.txt` — Python dependencies
- `README.md` — bilingual setup and usage
- `docs/` — demo instructions and real screenshots after testing
- `tests/` — offline structural checks
- `.gitignore` — excludes credentials and local environments


### Demo and validation
After a successful run save a real screenshot or recording as `docs/ocr-demo.png`. See [demo guide](docs/README.md). No fabricated result is supplied. Run `python -m unittest discover -s tests -v` for offline structure checks; these do not validate model inference. Full dependency installation and end-to-end execution remain unverified.

### References and attribution
Model: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english. Refactored from the original course exercise; add course author/source and verify rights before public release. No blanket license is asserted for third-party assets.

---
<a id="fa"></a>
## فارسی

نظر فارسی ← استخراج اختیاری متن با Tesseract ← ترجمه با GoogleTranslator ← مدل DistilBERT آموزش‌دیده روی SST-2 ← برچسب مثبت/منفی و امتیاز مدل.

نمونه اولیه بازآرایی‌شده آموزشی با مدل آماده است؛ آموزش مدل توسط توسعه‌دهنده یا استقرار تولیدی ادعا نمی‌شود.

### نصب و راه‌اندازی مستقل
پایتون ۳٫۱۱ نسخه ۶۴ بیتی پیشنهاد می‌شود (سازگاری کامل هنوز تست نشده). از گزینه Code → Download ZIP در گیت‌هاب فایل را بگیرید، استخراج کنید و ترمینال را در پوشه حاوی `requirements.txt` باز کنید. اینترنت لازم است.

ویندوز (PowerShell):
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
اگر فعال‌سازی مسدود شد، به جای `python` در تمام دستورات از `.\.venv\Scripts\python.exe` استفاده کنید؛ نیازی به تغییر سیاست امنیتی نیست.

لینوکس و مک:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
```
در اوبونتو در صورت نیاز بسته venv متناسب با نسخه پایتون را نصب کنید. برای خطای Import مسیر `python -m pip --version` را بررسی کنید. نسخه وابستگی‌ها بازه پیشنهادی هستند و قفل آزمایش‌شده محسوب نمی‌شوند.

### نصب OCR برای عکس (اختیاری برای ورودی متنی)
برای عکس باید نرم‌افزار Tesseract 5 و داده‌های دو زبان فارسی `fas` و انگلیسی `eng` نصب باشند. نصب pytesseract با pip کافی نیست.

**ویندوز:** از [صفحه نصب](https://github.com/UB-Mannheim/tesseract/wiki) نسخه ویندوز را نصب کنید. در صورت نبود زبان‌ها، فایل‌های [فارسی](https://github.com/tesseract-ocr/tessdata/raw/main/fas.traineddata) و [انگلیسی](https://github.com/tesseract-ocr/tessdata/raw/main/eng.traineddata) را بگیرید و فایل‌های لازم را در `C:\Program Files\Tesseract-OCR\tessdata\` قرار دهید. ممکن است مجوز مدیر لازم باشد. فایل دانلودشده نباید صفحه HTML باشد.
```powershell
$env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"
& $env:TESSERACT_CMD --version
& $env:TESSERACT_CMD --list-langs
```
اگر مسیر نصب متفاوت است اصلاح کنید. متغیر فوق فقط برای همین نشست ترمینال است. برنامه مسیر معمول ویندوز را خودکار بررسی می‌کند.

**اوبونتو/دبیان:**
```bash
sudo apt update
sudo apt install tesseract-ocr tesseract-ocr-fas tesseract-ocr-eng
```
**مک با Homebrew:** `brew install tesseract tesseract-lang`.
در لینوکس و مک `tesseract --version` و `tesseract --list-langs` را اجرا کنید. هر دو زبان باید دیده شوند. اگر داده‌ها در مسیر سفارشی هستند، `TESSDATA_PREFIX` را روی پوشه حاوی فایل‌های traineddata تنظیم کنید.


### اجرا
```bash
python app.py
```
آدرس محلی چاپ‌شده در ترمینال (معمولاً http://127.0.0.1:7860) را در مرورگر باز کنید. ترمینال باید فعال بماند؛ Ctrl+C برنامه را متوقف می‌کند. اگر پورت اشغال است نمونه قبلی را ببندید یا آدرس چاپ‌شده را باز کنید. این نسخه سرویس عمومی مستقرشده نیست.

### تست و استفاده
۱. متن «کیفیت عالی بود و از خریدم راضی هستم» را بدون عکس وارد کنید؛ انتظار برچسب مثبت داریم (تضمین نیست).
۲. متن «اصلا راضی نیستم و محصول خراب بود» را امتحان کنید.
۳. کادر متن را خالی کنید و عکس واضح برش‌خورده یک کامنت را وارد کنید. اگر هر دو ورودی پر باشند متن اولویت دارد. متن استخراج‌شده و ترجمه را قبل از اعتماد به برچسب بررسی کنید. هر نظر حداکثر ۴۵۰۰ کاراکتر؛ متن طولانی در مدل ممکن است کوتاه شود.
۴. خطای OCR: مسیر اجرایی و زبان‌ها را چک کنید؛ اگر متن خالی است عکس واضح‌تر و برش نزدیک‌تر انتخاب کنید یا متن را دستی وارد کنید. خطای ترجمه: اتصال به سرویس ترجمه؛ خطای مدل: دسترسی Hugging Face، فضای دیسک و PyTorch. اولین اجرا مدل را دانلود می‌کند؛ CPU کافی ولی کندتر است.
متن برای ترجمه به سرویس ثالث ارسال می‌شود؛ از داده ساختگی یا ناشناس استفاده کنید. احساس مثبت الزاماً پیشنهاد خرید نیست؛ مدل نظر خنثی/ترکیبی را جدا نمی‌کند. امتیاز ۹۹٪ نمونه اولیه دقت کل مدل نیست.

### ساختار فایل‌ها
- `app.py`: نقطه شروع و منطق برنامه
- `requirements.txt`: وابستگی‌های پایتون
- `README.md`: راهنمای دوزبانه
- `docs/`: راهنمای دمو و محل خروجی واقعی
- `tests/`: تست ساختاری آفلاین
- `.gitignore`: جلوگیری از انتشار توکن و محیط مجازی


### دمو و وضعیت اعتبارسنجی
پس از اجرای موفق فایل `docs/ocr-demo.png` را ذخیره کنید. [راهنمای تهیه دمو](docs/README.md). هیچ خروجی ساختگی درج نشده است. برای تست ساختاری `python -m unittest discover -s tests -v` را اجرا کنید؛ این تست صحت عملکرد مدل را ثابت نمی‌کند. نصب کامل وابستگی‌ها و اجرای انتهابه‌انتها هنوز تأیید نشده‌اند.

### منابع و حقوق انتشار
مدل: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english. پروژه از تمرین آموزشی بازآرایی شده است؛ پیش از انتشار نام منبع آموزشی و مجوز استفاده از کد و تصاویر را بررسی و درج کنید.
