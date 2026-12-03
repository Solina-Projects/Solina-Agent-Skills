<div dir="rtl">

# 🧰 مهارت‌های ایجنت سولینا

<p align="center">
  <img src="assets/icon-512.png" alt="Solina Agent Skills icon" width="120" height="120">
</p>

> مجموعه‌ای کاربردی و امن از **195 مهارت ایجنت** برای Muse، Claude Code و ایجنت‌های سازگار — مهندسی اندروید، رام سفارشی، طراحی، گیت‌هاب، سرور، مرورگر، پیام‌رسان و بیشتر. هر مهارت یک پوشه با فایل `SKILL.md` است که به ایجنت می‌گوید کی و چطور از آن استفاده کند.

## 🚀 نحوه استفاده

۱. **یک مهارت را کپی کن** — یک پوشه (مثلاً `skills/keenable`) را به پوشه مهارت‌های ایجنت خودت ببر، یا
۲. **کل ریپو را کلون کن** — `git clone https://github.com/Solina-Projects/Solina-Agent-Skills.git` و ایجنت را به پوشه `skills/` وصل کن.

هر مهارت با فرمت [Agent Skills](https://agentskills.io) نوشته شده: یک `SKILL.md` با فرانت‌متر YAML (`name` و `description`) به‌همراه دستورالعمل‌ها، مرجع‌ها و اسکریپت‌های مخصوص آن کار.

## 📚 مهارت‌ها

بر اساس دسته‌بندی مرور کن، یا با <kbd>Ctrl</kbd>/<kbd>⌘</kbd>+<kbd>F</kbd> مهارت را با نامش پیدا کن.

### 🤖 اندروید و موبایل (25)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🤖 | [`accessibility`](skills/accessibility) | دسترس‌پذیری اندروید — TalkBack، توضیح محتوا، اندازه لمس و کنتراست. |
| 🤖 | [`adaptive-ui`](skills/adaptive-ui) | رابط تطبیقی اندروید برای گوشی، تبلت، تاشو و کروم‌بوک. |
| 🤖 | [`android-architecture`](skills/android-architecture) | معماری MVVM و Clean Architecture با جریان داده یک‌طرفه. |
| 🤖 | [`android-automation-accessibility`](skills/android-automation-accessibility) | اتوماسیون اندروید با اینتنت، ADB، Appium و سرویس دسترس‌پذیری. |
| 🤖 | [`android-engineering`](skills/android-engineering) | ساخت، دیباگ، تست و بهینه‌سازی اپ اندروید با کاتلین و Compose. |
| 🤖 | [`android-setup`](skills/android-setup) | راه‌اندازی پروژه اندروید — بیلد فایل، کاتالوگ نسخه و تنظیمات پایه. |
| 🤖 | [`android-testing`](skills/android-testing) | تست اندروید — یونیت، UI، ویومدل، DAO و اسکرین‌شات. |
| 🤖 | [`apk-run`](skills/apk-run) | اجرای کامل APK — بررسی ایستا، نصب، اسکرین‌شات و بررسی کرش روی گوشی. |
| 🤖 | [`biometrics`](skills/biometrics) | احراز هویت بیومتریک اندروید — اثر انگشت، چهره و BiometricPrompt. |
| 🤖 | [`compose-animation`](skills/compose-animation) | انیمیشن Jetpack Compose — سیستم حرکتی M3 Expressive. |
| 🤖 | [`compose-navigation`](skills/compose-navigation) | ناوبری Compose — NavHost، بک‌استک و دیپ‌لینک. |
| 🤖 | [`compose-ui`](skills/compose-ui) | بهترین روش‌های UI در Compose — Composable، Scaffold و LazyColumn. |
| 🤖 | [`google-apps-android`](skills/google-apps-android) | مدیریت و اتصال اپ‌های گوگل در اندروید. |
| 🤖 | [`google-ecosystem`](skills/google-ecosystem) | اتصال سرویس‌های گوگل و اپ‌های اندروید. |
| 🤖 | [`hilt-di`](skills/hilt-di) | تزریق وابستگی Hilt در اندروید. |
| 🤖 | [`kotlin-patterns`](skills/kotlin-patterns) | الگوهای اصیل کاتلین — کوروتین، Flow و اسکوپ. |
| 🤖 | [`m3-expressive`](skills/m3-expressive) | الگوهای طراحی Material 3 Expressive در Compose. |
| 🤖 | [`material-3`](skills/material-3) | پیاده‌سازی Material Design 3 — Compose، فلاتر و وب. |
| 🤖 | [`material3`](skills/material3) | کامپوننت‌ها و تم Material 3 Expressive در اندروید. |
| 🤖 | [`notifications`](skills/notifications) | نوتیفیکیشن اندروید — پوش، لوکال، چنل و FCM. |
| 🤖 | [`performance`](skills/performance) | عملکرد اپ اندروید — ریکامپوزیشن، بیس‌لاین پروفایل و R8. |
| 🤖 | [`permissions`](skills/permissions) | مجوزهای زمان اجرای اندروید — دوربین، موقعیت و حافظه. |
| 🤖 | [`play-store-release`](skills/play-store-release) | فرایند انتشار در پلی‌استور — AAB، امضا و ترک انتشار. |
| 🤖 | [`security`](skills/security) | امنیت اپ اندروید — Keystore، رمزنگاری و پین گواهی. |
| 🤖 | [`solina-android`](skills/solina-android) | ساخت اپ‌های سولینا — Compose، Media3، RTL فارسی و وزیری‌متن. |

### 📱 اکسپو و ری‌اکت نیتیو (16)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 📱 | [`expo-animation`](skills/expo-animation) | انیمیشن در اکسپو — Reanimated، ژست و هپتیک. |
| 📱 | [`expo-app-clip`](skills/expo-app-clip) | افزودن App Clip به اپ اکسپو. |
| 📱 | [`expo-brownfield`](skills/expo-brownfield) | ادغام اکسپو و ری‌اکت نیتیو در اپ نیتیو موجود. |
| 📱 | [`expo-data-fetching`](skills/expo-data-fetching) | دریافت داده در اکسپو — fetch، React Query و آفلاین. |
| 📱 | [`expo-dev-client`](skills/expo-dev-client) | ساخت و توزیع دیو کلاینت اکسپو برای تست داخلی. |
| 📱 | [`expo-dom`](skills/expo-dom) | اجرای کد وب در وب‌ویو روی نیتیو با Expo DOM. |
| 📱 | [`expo-examples`](skills/expo-examples) | پروژه‌های نمونه رسمی اکسپو — ~۷۰ ادغام آماده. |
| 📱 | [`expo-migrate-module`](skills/expo-migrate-module) | مهاجرت ماژول نیتیو اکسپو از API 1.0 به ماکرو 2.0. |
| 📱 | [`expo-module`](skills/expo-module) | ساخت ماژول نیتیو اکسپو با Swift، کاتلین و TypeScript. |
| 📱 | [`expo-native-ui`](skills/expo-native-ui) | ساخت صفحه‌های نیتیو در اکسپو — HIG، رنگ معنایی و SF Symbols. |
| 📱 | [`expo-overview`](skills/expo-overview) | نقطه ورود هر کار اکسپو/EAS — اول این مهارت را بخوان. |
| 📱 | [`expo-project-structure`](skills/expo-project-structure) | ساختار پوشه پروژه جدید اکسپو با Expo Router. |
| 📱 | [`expo-router`](skills/expo-router) | ناوبری و روتینگ Expo Router — فایل‌محور و مودال. |
| 📱 | [`expo-ui`](skills/expo-ui) | UI نیتیو با پکیج @expo/ui — SwiftUI و Compose واقعی. |
| 📱 | [`expo-upgrade`](skills/expo-upgrade) | ارتقای نسخه SDK اکسپو و رفع مشکل وابستگی‌ها. |
| 📱 | [`expo-web-to-native`](skills/expo-web-to-native) | تبدیل وب‌اپ ری‌اکت به اپ نیتیو با اکسپو. |

### 🧱 رام سفارشی و کرنل (4)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🧱 | [`custom-rom-development`](skills/custom-rom-development) | تحقیق، بیلد و دیباگ رام سفارشی AOSP، کرنل و دیوایس‌تری. |
| 🧱 | [`kernel-development-skills`](skills/kernel-development-skills) | گردش کار مهندسان کرنل لینوکس — درایور، دیوایس‌تری و آپ‌استریم. |
| 🧱 | [`lunaris-rom-build`](skills/lunaris-rom-build) | بیلد رام Lunaris برای alioth (پوکو F3) از دیوایس‌تری موجود. |
| 🧱 | [`smali_verifyerror_repair`](skills/smali_verifyerror_repair) | تعمیر کرش VerifyError در اسمالی — اول لاگ‌کت را بخوان. |

### 🎨 طراحی و رابط کاربری (32)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🎨 | [`algorithmic-art`](skills/algorithmic-art) | ساخت هنر الگوریتمی با p5.js و تصادفی بذردار. |
| 🎨 | [`antislop-copywriting`](skills/antislop-copywriting) | نوشتن متن بدون کلیشه هوش مصنوعی — تیتر، لحن و CTA. |
| 🎨 | [`antislop-human`](skills/antislop-human) | دسترس‌پذیری انسانی — کنتراست، کیبورد، فوکوس و حالت‌های تعامل. |
| 🎨 | [`antislop-layoutmobile`](skills/antislop-layoutmobile) | چیدمان موبایل بدون نقص — گرید، سرریز و اهداف لمسی. |
| 🎨 | [`antislop-ui`](skills/antislop-ui) | رابط کاربری بدون کلیشه — رنگ، چیدمان، کامپوننت و حرکت. |
| 🎨 | [`banner-design`](skills/banner-design) | طراحی بنر برای شبکه‌های اجتماعی، تبلیغات، هیرو و چاپ. |
| 🎨 | [`brand`](skills/brand) | صدای برند، هویت بصری و چارچوب پیام‌رسانی. |
| 🎨 | [`brand-guidelines`](skills/brand-guidelines) | اعمال رنگ‌ها و تایپوگرافی رسمی Anthropic روی آثار. |
| 🎨 | [`canvas-design`](skills/canvas-design) | خلق آثار بصری زیبا در PNG و PDF با فلسفه طراحی. |
| 🎨 | [`cursor-rig`](skills/cursor-rig) | چرخش سر شخصیت نقاشی به‌دنبال نشانگر موس. |
| 🎨 | [`design`](skills/design) | طراحی جامع — لوگو، هویت برند، بنر، آیکن و اسلاید. |
| 🎨 | [`design-system`](skills/design-system) | معماری توکن و مشخصات کامپوننت در سیستم طراحی. |
| 🎨 | [`design-taste-frontend`](skills/design-taste-frontend) | ساخت وب‌سایت شرکتی حرفه‌ای در سطح فیگما — بدون کلیشه. |
| 🎨 | [`design-tokens`](skills/design-tokens) | پایه سیستم طراحی Material 3 — تم، رنگ، فاصله و شکل. |
| 🎨 | [`dimensional-drawing`](skills/dimensional-drawing) | نقشه ابعادی تک‌رنگ به سبک اپل برای کامپوننت یا محصول. |
| 🎨 | [`dimensional-drawing-motion`](skills/dimensional-drawing-motion) | تبدیل نقشه ابعادی به فیلم حرکتی ~۱۰ ثانیه‌ای. |
| 🎨 | [`exploded-view`](skills/exploded-view) | توضیح‌دهنده سه‌بعدی تعاملی — نمای منفجرشده و برش مقطعی. |
| 🎨 | [`expo-design-system`](skills/expo-design-system) | ساخت و نگهداری دیزاین سیستم در اپ اکسپو. |
| 🎨 | [`figma-design`](skills/figma-design) | ساخت و نگهداری فایل فیگما — کامپوننت و هندآف. |
| 🎨 | [`frame-capture`](skills/frame-capture) | ضبط صفحه وب به MP4 روان ۶۰ فریم با ساعت مجازی. |
| 🎨 | [`frontend-design`](skills/frontend-design) | راهنمای طراحی بصری متمایز برای UI جدید. |
| 🎨 | [`hallmark`](skills/hallmark) | طراحی وب‌سایت و صفحه جدید که «طراحی‌شده» به نظر برسد، نه تولیدی. |
| 🎨 | [`impeccable`](skills/impeccable) | طراحی، نقد و پولیش رابط کاربری — وب، موبایل و داشبورد. |
| 🎨 | [`motion-assets`](skills/motion-assets) | برنامه‌ریزی و تولید تصاویر و کلیپ‌های سایت متحرک با مدل‌های AI. |
| 🎨 | [`persian-rtl-design`](skills/persian-rtl-design) | قوانین طراحی فارسی‌اول و RTL برای محصولات ناصر. |
| 🎨 | [`slides`](skills/slides) | ساخت ارائه HTML استراتژیک با Chart.js. |
| 🎨 | [`stageshow`](skills/stageshow) | ساخت UI تقلبی محصول برای دموی بازاریابی و هیرو. |
| 🎨 | [`theme-factory`](skills/theme-factory) | تم‌بندی آثار با ۱۰ تم آماده یا تم ساخته‌شده لحظه‌ای. |
| 🎨 | [`ui-styling`](skills/ui-styling) | ساخت UI زیبا با shadcn/ui و Tailwind. |
| 🎨 | [`ui-ux-design`](skills/ui-ux-design) | طراحی تجربه محصول — جریان، سیستم طراحی و مشخصات بصری. |
| 🎨 | [`ui-ux-pro-max`](skills/ui-ux-pro-max) | هوش طراحی UI/UX — استایل، پالت، فونت و گایدلاین قابل‌جستجو. |
| 🎨 | [`web-design-guidelines`](skills/web-design-guidelines) | بازبینی UI بر اساس دستورالعمل‌های رابط وب. |

### 💻 زبان‌ها و فریم‌ورک‌ها (17)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 💻 | [`api-and-interface-design`](skills/api-and-interface-design) | طراحی API و اینترفیس پایدار — REST، GraphQL و مرز ماژول‌ها. |
| 💻 | [`async-python-patterns`](skills/async-python-patterns) | asyncio و برنامه‌نویسی هم‌زمان پایتون برای کارایی بالا. |
| 💻 | [`django-pro`](skills/django-pro) | جنگو 5 — ویوی ناهمگام، DRF، سلری و چنل. |
| 💻 | [`fast-anything`](skills/fast-anything) | سریع‌کردن کد کند با پورت توابع داغ به Rust. |
| 💻 | [`fastapi-pro`](skills/fastapi-pro) | API ناهمگام پرسرعت با FastAPI، SQLAlchemy و Pydantic. |
| 💻 | [`fastapi-templates`](skills/fastapi-templates) | قالب پروژه FastAPI آماده تولید. |
| 💻 | [`javascript-pro`](skills/javascript-pro) | جاوااسکریپت مدرن — ES6+، ناهمگام و Node.js. |
| 💻 | [`nextjs-app-router-patterns`](skills/nextjs-app-router-patterns) | نکست‌جی‌اس 14+ با App Router و Server Components. |
| 💻 | [`nodejs-best-practices`](skills/nodejs-best-practices) | اصول توسعه Node.js — انتخاب فریم‌ورک، امنیت و معماری. |
| 💻 | [`python-patterns`](skills/python-patterns) | اصول توسعه پایتون — فریم‌ورک، تایپ‌هینت و ساختار پروژه. |
| 💻 | [`python-pro`](skills/python-pro) | پایتون 3.12+ مدرن — ناهمگام، uv، ruff و FastAPI. |
| 💻 | [`python-testing-patterns`](skills/python-testing-patterns) | استراتژی تست پایتون با pytest و TDD. |
| 💻 | [`rust-anything`](skills/rust-anything) | پورت کد به Rust با CLI — از یک تابع تا کل اپ. |
| 💻 | [`rust-best-practices`](skills/rust-best-practices) | نوشتن Rust اصیل، مقاوم و قابل‌نگهداری. |
| 💻 | [`rust-port`](skills/rust-port) | پورت کد C، پایتون یا JS به Rust اصیل. |
| 💻 | [`rust-review`](skills/rust-review) | بازبینی کد Rust — ایدیوم، API و امنیت با گزارش اولویت‌دار. |
| 💻 | [`typescript-expert`](skills/typescript-expert) | متخصص تایپ‌اسکریپت — تایپ سطح بالا، مونورپو و مهاجرت. |

### 🛠️ کیفیت کد و گردش کار (41)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🛠️ | [`antislop-code`](skills/antislop-code) | پاک‌کردن کامنت‌های کلیشه‌ای هوش مصنوعی بدون دست‌زدن به کد. |
| 🛠️ | [`archify`](skills/archify) | ساخت نمودارهای معماری و توضیح‌دهنده تک‌صفحه‌ای به‌صورت HTML تعاملی. |
| 🛠️ | [`archify-review`](skills/archify-review) | بررسی ایشو و PR از نظر ارزش، هزینه و اثر برای تصمیم نگهداری. |
| 🛠️ | [`archify-tuning`](skills/archify-tuning) | بهبود دقت نمودار و سرعت نگارش Archify با آزمایش و ارزیابی. |
| 🛠️ | [`brainstorming`](skills/brainstorming) | طوفان فکری پیش از ساخت‌های مهم — درک «چرا» بدون بازجویی. |
| 🛠️ | [`code-review-and-quality`](skills/code-review-and-quality) | بازبینی چندبعدی کد پیش از مرج. |
| 🛠️ | [`code-review-testing`](skills/code-review-testing) | بازبینی کد، عیب‌یابی و طراحی تست و آمادگی انتشار. |
| 🛠️ | [`code-simplification`](skills/code-simplification) | ساده‌سازی کد بدون تغییر رفتار. |
| 🛠️ | [`constraint-driven-development`](skills/constraint-driven-development) | ثبت معیار کیفیت پروژه در CONSTRAINTS.md و جلوگیری از پایین‌آمدنش. |
| 🛠️ | [`context-engineering`](skills/context-engineering) | بهینه‌سازی کانتکست ایجنت — شروع سشن و فایل‌های قانون. |
| 🛠️ | [`debugging-and-error-recovery`](skills/debugging-and-error-recovery) | دیباگ سیستماتیک تا علت ریشه‌ای — به‌جای حدس. |
| 🛠️ | [`deprecation-and-migration`](skills/deprecation-and-migration) | مدیریت منسوخ‌سازی و مهاجرت — API، دیتابیس و فیچر. |
| 🛠️ | [`discernment-nudge`](skills/discernment-nudge) | تلنگر تشخیص — مکث و بازبینی پیش از تصمیم. |
| 🛠️ | [`doc-coauthoring`](skills/doc-coauthoring) | همکاری ساخت‌یافته در نوشتن مستندات و مشخصات فنی. |
| 🛠️ | [`documentation-and-adrs`](skills/documentation-and-adrs) | ثبت تصمیم‌ها و ADR — چرا این انتخاب شد. |
| 🛠️ | [`doubt-driven-development`](skills/doubt-driven-development) | بازبینی خصمانه هر تصمیم مهم پیش از اجرا. |
| 🛠️ | [`git-workflow-and-versioning`](skills/git-workflow-and-versioning) | گردش کار گیت — کامیت، برنچ، PR و انتشار. |
| 🛠️ | [`google-account-privacy`](skills/google-account-privacy) | بررسی امنیت و حریم خصوصی حساب گوگل. |
| 🛠️ | [`handling_pasted_secrets`](skills/handling_pasted_secrets) | برخورد با رمزهای چسبانده‌شده در چت — لو رفته فرض کن، تکرار نکن. |
| 🛠️ | [`idea-refine`](skills/idea-refine) | پالایش ایده خام به مفهوم تیز و اجرایی. |
| 🛠️ | [`incremental-implementation`](skills/incremental-implementation) | پیاده‌سازی تدریجی در برش‌های نازک و قابل‌تأیید. |
| 🛠️ | [`internal-comms`](skills/internal-comms) | نوشتن ارتباطات داخلی شرکت — گزارش وضعیت و به‌روزرسانی. |
| 🛠️ | [`interview-me`](skills/interview-me) | مصاحبه تک‌سؤالی برای استخراج خواسته واقعی کاربر. |
| 🛠️ | [`planning-and-task-breakdown`](skills/planning-and-task-breakdown) | شکستن کار بزرگ به تسک‌های مرتب و قابل‌اجرا. |
| 🛠️ | [`recurring_round_promises`](skills/recurring_round_promises) | قوانین قول‌دادن در گزارش‌های دوره‌ای — اول اقدام را بررسی کن. |
| 🛠️ | [`security-and-hardening`](skills/security-and-hardening) | سخت‌افزاری کد در برابر آسیب‌پذیری — OWASP و زنجیره تأمین. |
| 🛠️ | [`security_stop_approval`](skills/security_stop_approval) | توقف فوری وقتی چک امنیتی کاری را متوقف می‌کند. |
| 🛠️ | [`shipping-and-launch`](skills/shipping-and-launch) | آماده‌سازی لانچ پروداکشن — چک‌لیست و رول‌بک. |
| 🛠️ | [`simplify-codebase`](skills/simplify-codebase) | ممیزی ساده‌سازی — حذف کد مرده و پیچیدگی تصادفی. |
| 🛠️ | [`site-check`](skills/site-check) | تأیید صفحه وب سه‌بعدی در مرورگرهای واقعی پیش از انتشار. |
| 🛠️ | [`skill-creator`](skills/skill-creator) | ساخت، ویرایش و ارزیابی مهارت جدید. |
| 🛠️ | [`software-engineering`](skills/software-engineering) | برنامه‌ریزی و پیاده‌سازی تغییرات نرم‌افزاری قابل‌نگهداری. |
| 🛠️ | [`source-driven-development`](skills/source-driven-development) | استناد به مستندات رسمی پیش از پیاده‌سازی. |
| 🛠️ | [`spec-driven-development`](skills/spec-driven-development) | نوشتن مشخصات پیش از کدنویسی — PRD و نقشه قابلیت. |
| 🛠️ | [`superpowers-dispatching-parallel-agents`](skills/superpowers-dispatching-parallel-agents) | اعزام ساب‌ایجنت‌های موازی برای کارهای مستقل. |
| 🛠️ | [`superpowers-subagent-driven-development`](skills/superpowers-subagent-driven-development) | اجرای پلن با ساب‌ایجنت جدا برای هر تسک. |
| 🛠️ | [`test-driven-development`](skills/test-driven-development) | توسعه تست‌محور — چرخه قرمز-سبز-بازسازی. |
| 🛠️ | [`test-value`](skills/test-value) | بهبود ارزش تست و هزینه بازخورد — تست کند و شکننده. |
| 🛠️ | [`tool-access-security`](skills/tool-access-security) | استفاده امن از ابزار، OAuth و رمزها با حداقل دسترسی. |
| 🛠️ | [`using-agent-skills`](skills/using-agent-skills) | کشف و فراخوانی مهارت‌ها — متااسکیل همه مهارت‌ها. |
| 🛠️ | [`verify-live-state`](skills/verify-live-state) | تأیید وضعیت زنده پیش از ادعا — بدون مدرک تازه، ادعای تکمیل نیست. |

### ☁️ سرور، دواپس و گیت‌هاب (16)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| ☁️ | [`ci-cd-and-automation`](skills/ci-cd-and-automation) | راه‌اندازی خط لوله CI/CD — گیت کیفیت، تست و استقرار. |
| ☁️ | [`ci-cd-android`](skills/ci-cd-android) | CI/CD مخصوص اندروید — بیلد، تست و انتشار خودکار. |
| ☁️ | [`eas-app-stores`](skills/eas-app-stores) | بیلد و سابمیت اپ با EAS به TestFlight و استورها. |
| ☁️ | [`eas-hosting`](skills/eas-hosting) | استقرار وب‌سایت و API اکسپو روی EAS Hosting. |
| ☁️ | [`eas-observe`](skills/eas-observe) | مانیتورینگ EAS Observe — متریک لانچ، کرش و روت. |
| ☁️ | [`eas-simulator`](skills/eas-simulator) | اجرای اپ روی شبیه‌ساز ابری EAS — iOS و اندروید. |
| ☁️ | [`eas-update`](skills/eas-update) | به‌روزرسانی هوایی (OTA) با EAS Update و چنل‌ها. |
| ☁️ | [`eas-update-insights`](skills/eas-update-insights) | سلامت آپدیت OTA — نرخ کرش، نصب و پذیرش. |
| ☁️ | [`eas-workflows`](skills/eas-workflows) | نوشتن فایل YAML ورک‌فلو EAS برای CI/CD اکسپو. |
| ☁️ | [`github-operations`](skills/github-operations) | مدیریت ریپو، ایشو، PR، ریلیز و اکشن گیت‌هاب. |
| ☁️ | [`gradle`](skills/gradle) | سیستم بیلد Gradle — وابستگی، کاتالوگ نسخه و فلِیوِر. |
| ☁️ | [`kitesurf`](skills/kitesurf) | مرورگر ابری کلادفلر به‌عنوان جایگزین وقتی مرورگر موس نمی‌تواند سایتی را بخواند. |
| ☁️ | [`mcp-builder`](skills/mcp-builder) | ساخت سرور MCP باکیفیت برای اتصال LLM به سرویس‌ها. |
| ☁️ | [`phone-device-control`](skills/phone-device-control) | کار با گوشی اندروید از طریق ADB و ابزار مدیریت دستگاه. |
| ☁️ | [`selfbot-feature-release`](skills/selfbot-feature-release) | انتشار تریگر جدید برای سلف‌بات تلگرام. |
| ☁️ | [`vercel-react-best-practices`](skills/vercel-react-best-practices) | بهینه‌سازی عملکرد ری‌اکت و نکست‌جی‌اس از ورسل. |

### 🧠 هوش مصنوعی، ایجنت و MCP (7)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🧠 | [`academy-guide`](skills/academy-guide) | پیش از پاسخ به «کلود چطور کار می‌کند؟» دوره و آموزش مناسب از Claude Academy پیشنهاد می‌دهد. |
| 🧠 | [`claude-api`](skills/claude-api) | مرجع Claude API — مدل‌ها، قیمت، استریم، تولز و MCP. |
| 🧠 | [`craft-anything`](skills/craft-anything) | بازسازی کلین‌روم اپ و سایت — مطالعه رفتار و ساخت نسخه جدید از صفر. |
| 🧠 | [`find-skills`](skills/find-skills) | پیدا و نصب مهارت ایجنت وقتی کاربر دنبال «چطور X را انجام دهم» است. |
| 🧠 | [`gortex`](skills/gortex) | موتور هوش کد — ایندکس ریپو به گراف دانش و پاسخ نماد و اثر تغییر. |
| 🧠 | [`iran-mcp`](skills/iran-mcp) | سایت‌های ایرانی با MCP — دیجی‌کالا، ترب، دیوار و ۹۰ سرویس دیگر. |
| 🧠 | [`keenable`](skills/keenable) | جستجو و دریافت صفحه وب به‌صورت مارک‌داون تمیز با API کین‌ایبل. |

### 💬 پیام‌رسان و شبکه‌های اجتماعی (7)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 💬 | [`instagram-integration`](skills/instagram-integration) | اتصال حساب حرفه‌ای اینستاگرام با API رسمی متا. |
| 💬 | [`messaging-social-operations`](skills/messaging-social-operations) | هماهنگی کارهای مجاز در تلگرام، واتساپ و اینستاگرام. |
| 💬 | [`slack-gif-creator`](skills/slack-gif-creator) | ساخت گیف متحرک بهینه برای اسلک. |
| 💬 | [`telegram-integration`](skills/telegram-integration) | ساخت و اجرای ربات تلگرام با Bot API. |
| 💬 | [`telegram-text-safely`](skills/telegram-text-safely) | ارسال امن متن تلگرام — اسکیپ و تست متن خصمانه. |
| 💬 | [`tiktok-photo-edit-codes`](skills/tiktok-photo-edit-codes) | ویرایش عکس با کد کوتاه ارسالی در تیک‌تاک. |
| 💬 | [`whatsapp-integration`](skills/whatsapp-integration) | اتصال واتساپ بیزینس با پلتفرم رسمی. |

### 🎬 رسانه، سند و فایل (7)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🎬 | [`alpha-cutout`](skills/alpha-cutout) | تبدیل کلیپ به انیمیشن شفاف (آلفا) آماده وب با کلیدزنی کروما. |
| 🎬 | [`docx`](skills/docx) | ساخت، خواندن و ویرایش سند Word — جدول، تصویر و ترک‌چنج. |
| 🎬 | [`pdf`](skills/pdf) | خواندن، ساخت، ادغام، تقسیم و OCR فایل PDF. |
| 🎬 | [`perchance-image-gen`](skills/perchance-image-gen) | تولید تصویر AI با API پرچانس. |
| 🎬 | [`pptx`](skills/pptx) | ساخت و ویرایش ارائه پاورپوینت. |
| 🎬 | [`scroll-film`](skills/scroll-film) | بخش فیلم اسکرولی — پخش حرکت دوربین با اسکرول. |
| 🎬 | [`xlsx`](skills/xlsx) | خواندن، ساخت و ویرایش صفحه‌گسترده اکسل و CSV. |

### 🌐 وب و مرورگر (14)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🌐 | [`a11y-debugging`](skills/a11y-debugging) | دیباگ و ممیزی دسترس‌پذیری وب با Chrome DevTools — HTML معنایی، ARIA، کیبورد و کنتراست. |
| 🌐 | [`browser-automation`](skills/browser-automation) | ناوبری و اتوماسیون ایمن مرورگر — جستجو، فرم و سایت‌های لاگین‌دار. |
| 🌐 | [`browser-testing-with-devtools`](skills/browser-testing-with-devtools) | تست در مرورگر واقعی با Chrome DevTools — DOM، کنسول و شبکه. |
| 🌐 | [`chrome-devtools`](skills/chrome-devtools) | دیباگ و اتوماسیون مرورگر با Chrome DevTools از طریق MCP. |
| 🌐 | [`chrome-devtools-cli`](skills/chrome-devtools-cli) | اتوماسیون مرورگر و DevTools با اسکریپت شل و CLI. |
| 🌐 | [`cookie-debugging`](skills/cookie-debugging) | دیباگ کوکی و سشن با DevTools — خطای 401/403 و SameSite. |
| 🌐 | [`debug-optimize-lcp`](skills/debug-optimize-lcp) | دیباگ و بهینه‌سازی LCP و Core Web Vitals. |
| 🌐 | [`frontend-ui-engineering`](skills/frontend-ui-engineering) | ساخت UI تولیدی، دسترس‌پذیر و واکنش‌گرا. |
| 🌐 | [`inspect-in-devtools`](skills/inspect-in-devtools) | اتصال به UI کروم DevTools برای دیباگ تعاملی. |
| 🌐 | [`modern-web-guidance`](skills/modern-web-guidance) | جستجوی بهترین روش‌های وب مدرن — اول برای هر کار HTML/CSS اجرا کن. |
| 🌐 | [`threejs-scene`](skills/threejs-scene) | ساخت وب‌سایت سه‌بعدی با three.js — فقط با کد. |
| 🌐 | [`troubleshooting`](skills/troubleshooting) | عیب‌یابی اتصال DevTools وقتی صفحه یا سرور راه نمی‌افتد. |
| 🌐 | [`web-artifacts-builder`](skills/web-artifacts-builder) | ساخت آرتیفکت HTML پیچیده با React و Tailwind. |
| 🌐 | [`webapp-testing`](skills/webapp-testing) | تست وب‌اپ لوکال با Playwright — اسکرین‌شات و لاگ. |

### 🗄️ داده، بک‌اند و عملکرد (9)

|  | مهارت | چه کار می‌کند |
|---|---|---|
| 🗄️ | [`datastore`](skills/datastore) | DataStore اندروید — ذخیره تنظیمات و جایگزین SharedPreferences. |
| 🗄️ | [`firebase`](skills/firebase) | اتصال فایربیس به اندروید — Auth، Firestore و FCM. |
| 🗄️ | [`memory-leak-debugging`](skills/memory-leak-debugging) | عیب‌یابی نشت حافظه در جاوااسکریپت/Node.js با هیپ‌اسنپ‌شات. |
| 🗄️ | [`observability-and-instrumentation`](skills/observability-and-instrumentation) | لاگ، متریک و تریس برای دیدن رفتار پروداکشن. |
| 🗄️ | [`offline-first`](skills/offline-first) | معماری آفلاین‌اول — کش، سینک و UI خوش‌بینانه. |
| 🗄️ | [`performance-optimization`](skills/performance-optimization) | بهینه‌سازی عملکرد فرانت‌اند، بک‌اند و کوئری. |
| 🗄️ | [`retrofit`](skills/retrofit) | شبکه HTTP با Retrofit و OkHttp در اندروید. |
| 🗄️ | [`room-database`](skills/room-database) | دیتابیس محلی Room در اندروید — Entity، DAO و مهاجرت. |
| 🗄️ | [`supabase-android`](skills/supabase-android) | اتصال سوپابیس به اندروید با supabase-kt. |

## 🧭 انضباط گردش کار

این مجموعه انضباط گردش کار برگرفته از [obra/superpowers](https://github.com/obra/superpowers) را دارد: اول طوفان فکری، بعد پلن کوتاه، پیاده‌سازی در برش‌های کوچک قابل‌تأیید با تست، تأیید پیش از ادعای تکمیل، و بازبینی پس از هر تسک. دو مهارت اختصاصی آن [`superpowers-subagent-driven-development`](skills/superpowers-subagent-driven-development) و [`superpowers-dispatching-parallel-agents`](skills/superpowers-dispatching-parallel-agents) هستند؛ همین انضباط در `brainstorming`، `planning-and-task-breakdown`، `incremental-implementation`، `test-driven-development`، `debugging-and-error-recovery`، `verify-live-state`، `code-review-and-quality`، `git-workflow-and-versioning`، `skill-creator` و `using-agent-skills` هم تنیده شده است.

## 🔒 نکات امنیتی

- مهارت‌هایی که با رمز، پرداخت یا کنترل دستگاه سر و کار دارند، اول تأیید صریح کاربر را می‌خواهند — هیچ‌چیز خودبه‌خود ارسال یا شارژ نمی‌شود.
- هیچ رمزی در این ریپو ذخیره نشده است. کلیدهای API و توکن‌ها در صندوق امن خود کاربر یا روی سرور او می‌مانند، نه در فایل مهارت.

## 🌐 نسخه انگلیسی

همین فهرست به انگلیسی: [README.md](README.md).

---

*195 مهارت. ساخته‌شده با `scripts/generate_readme.py` — پس از افزودن مهارت جدید دوباره اجراش کن.*

</div>
