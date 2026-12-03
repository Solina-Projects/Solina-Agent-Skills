#!/usr/bin/env python3
"""Regenerate README.md and README-fa.md: tabular, emoji, categorized lists.

Reads every skills/*/SKILL.md frontmatter (name, description) with PyYAML,
shortens each description to one line, groups skills into categories, and
writes README.md (English) and README-fa.md (Persian) in place.

Run from the repo root:  python3 scripts/generate_readme.py

Persian one-liners live in DESCRIPTIONS_FA below. When a new skill is added,
add its Persian line there; the generator warns and falls back to English
until it exists. Category assignment is explicit in ASSIGN; any skill not
listed there fails the run so nothing is ever silently dropped.
"""
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required (pip install pyyaml)")
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

# (key, emoji, English title, Persian title)
CATEGORIES = [
    ("android", "🤖", "Android & Mobile", "اندروید و موبایل"),
    ("expo", "📱", "Expo & React Native", "اکسپو و ری‌اکت نیتیو"),
    ("rom", "🧱", "Custom ROMs & Kernels", "رام سفارشی و کرنل"),
    ("design", "🎨", "Design & UI", "طراحی و رابط کاربری"),
    ("languages", "💻", "Languages & Frameworks", "زبان‌ها و فریم‌ورک‌ها"),
    ("workflow", "🛠️", "Code Quality & Workflow", "کیفیت کد و گردش کار"),
    ("devops", "☁️", "Servers, DevOps & GitHub", "سرور، دواپس و گیت‌هاب"),
    ("ai", "🧠", "AI, Agents & MCP", "هوش مصنوعی، ایجنت و MCP"),
    ("messaging", "💬", "Messaging & Social", "پیام‌رسان و شبکه‌های اجتماعی"),
    ("media", "🎬", "Media, Docs & Files", "رسانه، سند و فایل"),
    ("web", "🌐", "Web & Browser", "وب و مرورگر"),
    ("data", "🗄️", "Data, Backend & Performance", "داده، بک‌اند و عملکرد"),
]

# Explicit category per skill. Every skill folder must appear here exactly once.
ASSIGN = {}
for _name in [
    "accessibility", "adaptive-ui", "android-architecture",
    "android-automation-accessibility", "android-engineering", "android-setup",
    "android-testing", "apk-run", "biometrics", "compose-animation",
    "compose-navigation", "compose-ui", "google-apps-android",
    "google-ecosystem", "hilt-di", "kotlin-patterns", "m3-expressive",
    "material-3", "material3", "notifications", "performance", "permissions",
    "play-store-release", "security", "solina-android",
]:
    ASSIGN[_name] = "android"
for _name in [
    "expo-animation", "expo-app-clip", "expo-brownfield", "expo-data-fetching",
    "expo-dev-client", "expo-dom", "expo-examples", "expo-migrate-module",
    "expo-module", "expo-native-ui", "expo-overview", "expo-project-structure",
    "expo-router", "expo-ui", "expo-upgrade", "expo-web-to-native",
]:
    ASSIGN[_name] = "expo"
for _name in [
    "custom-rom-development", "lunaris-rom-build", "kernel-development-skills",
    "smali_verifyerror_repair",
]:
    ASSIGN[_name] = "rom"
for _name in [
    "design", "design-system", "design-taste-frontend", "design-tokens",
    "banner-design", "brand", "brand-guidelines", "figma-design", "ui-styling",
    "ui-ux-design", "ui-ux-pro-max", "antislop-ui", "antislop-human",
    "antislop-layoutmobile", "antislop-copywriting", "persian-rtl-design",
    "theme-factory", "slides", "canvas-design", "algorithmic-art",
    "dimensional-drawing", "dimensional-drawing-motion", "exploded-view",
    "frame-capture", "motion-assets", "cursor-rig", "hallmark", "impeccable",
    "frontend-design", "web-design-guidelines", "stageshow",
    "expo-design-system",
]:
    ASSIGN[_name] = "design"
for _name in [
    "python-patterns", "python-pro", "python-testing-patterns",
    "async-python-patterns", "typescript-expert", "javascript-pro",
    "rust-best-practices", "rust-port", "rust-review", "rust-anything",
    "fast-anything", "nodejs-best-practices", "django-pro", "fastapi-pro",
    "fastapi-templates", "nextjs-app-router-patterns", "api-and-interface-design",
]:
    ASSIGN[_name] = "languages"
for _name in [
    "git-workflow-and-versioning", "code-review-and-quality",
    "code-review-testing", "test-driven-development",
    "debugging-and-error-recovery", "test-value", "code-simplification",
    "simplify-codebase", "incremental-implementation",
    "planning-and-task-breakdown", "spec-driven-development",
    "source-driven-development", "software-engineering", "archify",
    "archify-review", "archify-tuning", "skill-creator", "using-agent-skills",
    "superpowers-dispatching-parallel-agents",
    "superpowers-subagent-driven-development", "brainstorming",
    "doc-coauthoring", "documentation-and-adrs", "interview-me", "idea-refine",
    "discernment-nudge", "doubt-driven-development",
    "constraint-driven-development", "context-engineering", "verify-live-state",
    "site-check", "security_stop_approval", "recurring_round_promises",
    "handling_pasted_secrets", "tool-access-security", "security-and-hardening",
    "deprecation-and-migration", "shipping-and-launch", "internal-comms",
    "antislop-code", "google-account-privacy",
]:
    ASSIGN[_name] = "workflow"
for _name in [
    "ci-cd-and-automation", "ci-cd-android", "eas-app-stores", "eas-hosting",
    "eas-observe", "eas-simulator", "eas-update", "eas-update-insights",
    "eas-workflows", "vercel-react-best-practices", "github-operations",
    "mcp-builder", "kitesurf", "phone-device-control", "gradle",
    "selfbot-feature-release",
]:
    ASSIGN[_name] = "devops"
for _name in [
    "claude-api", "keenable", "iran-mcp", "gortex", "craft-anything",
    "find-skills", "academy-guide",
]:
    ASSIGN[_name] = "ai"
for _name in [
    "messaging-social-operations", "telegram-integration",
    "telegram-text-safely", "whatsapp-integration", "instagram-integration",
    "slack-gif-creator", "tiktok-photo-edit-codes",
]:
    ASSIGN[_name] = "messaging"
for _name in [
    "pdf", "docx", "pptx", "xlsx", "scroll-film", "perchance-image-gen",
    "alpha-cutout",
]:
    ASSIGN[_name] = "media"
for _name in [
    "browser-automation", "browser-testing-with-devtools", "chrome-devtools",
    "chrome-devtools-cli", "cookie-debugging", "debug-optimize-lcp",
    "inspect-in-devtools", "web-artifacts-builder", "webapp-testing",
    "modern-web-guidance", "frontend-ui-engineering", "a11y-debugging",
    "troubleshooting", "threejs-scene",
]:
    ASSIGN[_name] = "web"
for _name in [
    "datastore", "room-database", "retrofit", "supabase-android", "firebase",
    "offline-first", "observability-and-instrumentation",
    "performance-optimization", "memory-leak-debugging",
]:
    ASSIGN[_name] = "data"

# English one-liners derived from skill content where frontmatter has none.
DESC_OVERRIDE_EN = {
    "craft-anything": "Clean-room rebuild engine: point it at a website, app or game and an AI agent rebuilds a new version from observed behaviour.",
    "recurring_round_promises": "Rules for promises in recurring round reports: name the job that will perform a later action before promising it at a named time.",
}

# Persian one-liners, one per skill. Keep each to a single short line.
DESCRIPTIONS_FA = {
    "a11y-debugging": "دیباگ و ممیزی دسترس‌پذیری وب با Chrome DevTools — HTML معنایی، ARIA، کیبورد و کنتراست.",
    "academy-guide": "پیش از پاسخ به «کلود چطور کار می‌کند؟» دوره و آموزش مناسب از Claude Academy پیشنهاد می‌دهد.",
    "accessibility": "دسترس‌پذیری اندروید — TalkBack، توضیح محتوا، اندازه لمس و کنتراست.",
    "adaptive-ui": "رابط تطبیقی اندروید برای گوشی، تبلت، تاشو و کروم‌بوک.",
    "algorithmic-art": "ساخت هنر الگوریتمی با p5.js و تصادفی بذردار.",
    "alpha-cutout": "تبدیل کلیپ به انیمیشن شفاف (آلفا) آماده وب با کلیدزنی کروما.",
    "android-architecture": "معماری MVVM و Clean Architecture با جریان داده یک‌طرفه.",
    "android-automation-accessibility": "اتوماسیون اندروید با اینتنت، ADB، Appium و سرویس دسترس‌پذیری.",
    "android-engineering": "ساخت، دیباگ، تست و بهینه‌سازی اپ اندروید با کاتلین و Compose.",
    "android-setup": "راه‌اندازی پروژه اندروید — بیلد فایل، کاتالوگ نسخه و تنظیمات پایه.",
    "android-testing": "تست اندروید — یونیت، UI، ویومدل، DAO و اسکرین‌شات.",
    "antislop-code": "پاک‌کردن کامنت‌های کلیشه‌ای هوش مصنوعی بدون دست‌زدن به کد.",
    "antislop-copywriting": "نوشتن متن بدون کلیشه هوش مصنوعی — تیتر، لحن و CTA.",
    "antislop-human": "دسترس‌پذیری انسانی — کنتراست، کیبورد، فوکوس و حالت‌های تعامل.",
    "antislop-layoutmobile": "چیدمان موبایل بدون نقص — گرید، سرریز و اهداف لمسی.",
    "antislop-ui": "رابط کاربری بدون کلیشه — رنگ، چیدمان، کامپوننت و حرکت.",
    "api-and-interface-design": "طراحی API و اینترفیس پایدار — REST، GraphQL و مرز ماژول‌ها.",
    "apk-run": "اجرای کامل APK — بررسی ایستا، نصب، اسکرین‌شات و بررسی کرش روی گوشی.",
    "archify": "ساخت نمودارهای معماری و توضیح‌دهنده تک‌صفحه‌ای به‌صورت HTML تعاملی.",
    "archify-review": "بررسی ایشو و PR از نظر ارزش، هزینه و اثر برای تصمیم نگهداری.",
    "archify-tuning": "بهبود دقت نمودار و سرعت نگارش Archify با آزمایش و ارزیابی.",
    "async-python-patterns": "asyncio و برنامه‌نویسی هم‌زمان پایتون برای کارایی بالا.",
    "banner-design": "طراحی بنر برای شبکه‌های اجتماعی، تبلیغات، هیرو و چاپ.",
    "biometrics": "احراز هویت بیومتریک اندروید — اثر انگشت، چهره و BiometricPrompt.",
    "brainstorming": "طوفان فکری پیش از ساخت‌های مهم — درک «چرا» بدون بازجویی.",
    "brand": "صدای برند، هویت بصری و چارچوب پیام‌رسانی.",
    "brand-guidelines": "اعمال رنگ‌ها و تایپوگرافی رسمی Anthropic روی آثار.",
    "browser-automation": "ناوبری و اتوماسیون ایمن مرورگر — جستجو، فرم و سایت‌های لاگین‌دار.",
    "browser-testing-with-devtools": "تست در مرورگر واقعی با Chrome DevTools — DOM، کنسول و شبکه.",
    "canvas-design": "خلق آثار بصری زیبا در PNG و PDF با فلسفه طراحی.",
    "chrome-devtools": "دیباگ و اتوماسیون مرورگر با Chrome DevTools از طریق MCP.",
    "chrome-devtools-cli": "اتوماسیون مرورگر و DevTools با اسکریپت شل و CLI.",
    "ci-cd-and-automation": "راه‌اندازی خط لوله CI/CD — گیت کیفیت، تست و استقرار.",
    "ci-cd-android": "CI/CD مخصوص اندروید — بیلد، تست و انتشار خودکار.",
    "claude-api": "مرجع Claude API — مدل‌ها، قیمت، استریم، تولز و MCP.",
    "code-review-and-quality": "بازبینی چندبعدی کد پیش از مرج.",
    "code-review-testing": "بازبینی کد، عیب‌یابی و طراحی تست و آمادگی انتشار.",
    "code-simplification": "ساده‌سازی کد بدون تغییر رفتار.",
    "compose-animation": "انیمیشن Jetpack Compose — سیستم حرکتی M3 Expressive.",
    "compose-navigation": "ناوبری Compose — NavHost، بک‌استک و دیپ‌لینک.",
    "compose-ui": "بهترین روش‌های UI در Compose — Composable، Scaffold و LazyColumn.",
    "constraint-driven-development": "ثبت معیار کیفیت پروژه در CONSTRAINTS.md و جلوگیری از پایین‌آمدنش.",
    "context-engineering": "بهینه‌سازی کانتکست ایجنت — شروع سشن و فایل‌های قانون.",
    "cookie-debugging": "دیباگ کوکی و سشن با DevTools — خطای 401/403 و SameSite.",
    "craft-anything": "بازسازی کلین‌روم اپ و سایت — مطالعه رفتار و ساخت نسخه جدید از صفر.",
    "cursor-rig": "چرخش سر شخصیت نقاشی به‌دنبال نشانگر موس.",
    "custom-rom-development": "تحقیق، بیلد و دیباگ رام سفارشی AOSP، کرنل و دیوایس‌تری.",
    "datastore": "DataStore اندروید — ذخیره تنظیمات و جایگزین SharedPreferences.",
    "debug-optimize-lcp": "دیباگ و بهینه‌سازی LCP و Core Web Vitals.",
    "debugging-and-error-recovery": "دیباگ سیستماتیک تا علت ریشه‌ای — به‌جای حدس.",
    "deprecation-and-migration": "مدیریت منسوخ‌سازی و مهاجرت — API، دیتابیس و فیچر.",
    "design": "طراحی جامع — لوگو، هویت برند، بنر، آیکن و اسلاید.",
    "design-system": "معماری توکن و مشخصات کامپوننت در سیستم طراحی.",
    "design-taste-frontend": "ساخت وب‌سایت شرکتی حرفه‌ای در سطح فیگما — بدون کلیشه.",
    "design-tokens": "پایه سیستم طراحی Material 3 — تم، رنگ، فاصله و شکل.",
    "dimensional-drawing": "نقشه ابعادی تک‌رنگ به سبک اپل برای کامپوننت یا محصول.",
    "dimensional-drawing-motion": "تبدیل نقشه ابعادی به فیلم حرکتی ~۱۰ ثانیه‌ای.",
    "discernment-nudge": "تلنگر تشخیص — مکث و بازبینی پیش از تصمیم.",
    "django-pro": "جنگو 5 — ویوی ناهمگام، DRF، سلری و چنل.",
    "doc-coauthoring": "همکاری ساخت‌یافته در نوشتن مستندات و مشخصات فنی.",
    "documentation-and-adrs": "ثبت تصمیم‌ها و ADR — چرا این انتخاب شد.",
    "docx": "ساخت، خواندن و ویرایش سند Word — جدول، تصویر و ترک‌چنج.",
    "doubt-driven-development": "بازبینی خصمانه هر تصمیم مهم پیش از اجرا.",
    "eas-app-stores": "بیلد و سابمیت اپ با EAS به TestFlight و استورها.",
    "eas-hosting": "استقرار وب‌سایت و API اکسپو روی EAS Hosting.",
    "eas-observe": "مانیتورینگ EAS Observe — متریک لانچ، کرش و روت.",
    "eas-simulator": "اجرای اپ روی شبیه‌ساز ابری EAS — iOS و اندروید.",
    "eas-update": "به‌روزرسانی هوایی (OTA) با EAS Update و چنل‌ها.",
    "eas-update-insights": "سلامت آپدیت OTA — نرخ کرش، نصب و پذیرش.",
    "eas-workflows": "نوشتن فایل YAML ورک‌فلو EAS برای CI/CD اکسپو.",
    "exploded-view": "توضیح‌دهنده سه‌بعدی تعاملی — نمای منفجرشده و برش مقطعی.",
    "expo-animation": "انیمیشن در اکسپو — Reanimated، ژست و هپتیک.",
    "expo-app-clip": "افزودن App Clip به اپ اکسپو.",
    "expo-brownfield": "ادغام اکسپو و ری‌اکت نیتیو در اپ نیتیو موجود.",
    "expo-data-fetching": "دریافت داده در اکسپو — fetch، React Query و آفلاین.",
    "expo-design-system": "ساخت و نگهداری دیزاین سیستم در اپ اکسپو.",
    "expo-dev-client": "ساخت و توزیع دیو کلاینت اکسپو برای تست داخلی.",
    "expo-dom": "اجرای کد وب در وب‌ویو روی نیتیو با Expo DOM.",
    "expo-examples": "پروژه‌های نمونه رسمی اکسپو — ~۷۰ ادغام آماده.",
    "expo-migrate-module": "مهاجرت ماژول نیتیو اکسپو از API 1.0 به ماکرو 2.0.",
    "expo-module": "ساخت ماژول نیتیو اکسپو با Swift، کاتلین و TypeScript.",
    "expo-native-ui": "ساخت صفحه‌های نیتیو در اکسپو — HIG، رنگ معنایی و SF Symbols.",
    "expo-overview": "نقطه ورود هر کار اکسپو/EAS — اول این مهارت را بخوان.",
    "expo-project-structure": "ساختار پوشه پروژه جدید اکسپو با Expo Router.",
    "expo-router": "ناوبری و روتینگ Expo Router — فایل‌محور و مودال.",
    "expo-ui": "UI نیتیو با پکیج @expo/ui — SwiftUI و Compose واقعی.",
    "expo-upgrade": "ارتقای نسخه SDK اکسپو و رفع مشکل وابستگی‌ها.",
    "expo-web-to-native": "تبدیل وب‌اپ ری‌اکت به اپ نیتیو با اکسپو.",
    "fast-anything": "سریع‌کردن کد کند با پورت توابع داغ به Rust.",
    "fastapi-pro": "API ناهمگام پرسرعت با FastAPI، SQLAlchemy و Pydantic.",
    "fastapi-templates": "قالب پروژه FastAPI آماده تولید.",
    "figma-design": "ساخت و نگهداری فایل فیگما — کامپوننت و هندآف.",
    "find-skills": "پیدا و نصب مهارت ایجنت وقتی کاربر دنبال «چطور X را انجام دهم» است.",
    "firebase": "اتصال فایربیس به اندروید — Auth، Firestore و FCM.",
    "frame-capture": "ضبط صفحه وب به MP4 روان ۶۰ فریم با ساعت مجازی.",
    "frontend-design": "راهنمای طراحی بصری متمایز برای UI جدید.",
    "frontend-ui-engineering": "ساخت UI تولیدی، دسترس‌پذیر و واکنش‌گرا.",
    "git-workflow-and-versioning": "گردش کار گیت — کامیت، برنچ، PR و انتشار.",
    "github-operations": "مدیریت ریپو، ایشو، PR، ریلیز و اکشن گیت‌هاب.",
    "google-account-privacy": "بررسی امنیت و حریم خصوصی حساب گوگل.",
    "google-apps-android": "مدیریت و اتصال اپ‌های گوگل در اندروید.",
    "google-ecosystem": "اتصال سرویس‌های گوگل و اپ‌های اندروید.",
    "gortex": "موتور هوش کد — ایندکس ریپو به گراف دانش و پاسخ نماد و اثر تغییر.",
    "gradle": "سیستم بیلد Gradle — وابستگی، کاتالوگ نسخه و فلِیوِر.",
    "hallmark": "طراحی وب‌سایت و صفحه جدید که «طراحی‌شده» به نظر برسد، نه تولیدی.",
    "handling_pasted_secrets": "برخورد با رمزهای چسبانده‌شده در چت — لو رفته فرض کن، تکرار نکن.",
    "hilt-di": "تزریق وابستگی Hilt در اندروید.",
    "idea-refine": "پالایش ایده خام به مفهوم تیز و اجرایی.",
    "impeccable": "طراحی، نقد و پولیش رابط کاربری — وب، موبایل و داشبورد.",
    "incremental-implementation": "پیاده‌سازی تدریجی در برش‌های نازک و قابل‌تأیید.",
    "inspect-in-devtools": "اتصال به UI کروم DevTools برای دیباگ تعاملی.",
    "instagram-integration": "اتصال حساب حرفه‌ای اینستاگرام با API رسمی متا.",
    "internal-comms": "نوشتن ارتباطات داخلی شرکت — گزارش وضعیت و به‌روزرسانی.",
    "interview-me": "مصاحبه تک‌سؤالی برای استخراج خواسته واقعی کاربر.",
    "iran-mcp": "سایت‌های ایرانی با MCP — دیجی‌کالا، ترب، دیوار و ۹۰ سرویس دیگر.",
    "javascript-pro": "جاوااسکریپت مدرن — ES6+، ناهمگام و Node.js.",
    "keenable": "جستجو و دریافت صفحه وب به‌صورت مارک‌داون تمیز با API کین‌ایبل.",
    "kernel-development-skills": "گردش کار مهندسان کرنل لینوکس — درایور، دیوایس‌تری و آپ‌استریم.",
    "kitesurf": "مرورگر ابری کلادفلر به‌عنوان جایگزین وقتی مرورگر موس نمی‌تواند سایتی را بخواند.",
    "kotlin-patterns": "الگوهای اصیل کاتلین — کوروتین، Flow و اسکوپ.",
    "lunaris-rom-build": "بیلد رام Lunaris برای alioth (پوکو F3) از دیوایس‌تری موجود.",
    "m3-expressive": "الگوهای طراحی Material 3 Expressive در Compose.",
    "material-3": "پیاده‌سازی Material Design 3 — Compose، فلاتر و وب.",
    "material3": "کامپوننت‌ها و تم Material 3 Expressive در اندروید.",
    "mcp-builder": "ساخت سرور MCP باکیفیت برای اتصال LLM به سرویس‌ها.",
    "memory-leak-debugging": "عیب‌یابی نشت حافظه در جاوااسکریپت/Node.js با هیپ‌اسنپ‌شات.",
    "messaging-social-operations": "هماهنگی کارهای مجاز در تلگرام، واتساپ و اینستاگرام.",
    "modern-web-guidance": "جستجوی بهترین روش‌های وب مدرن — اول برای هر کار HTML/CSS اجرا کن.",
    "motion-assets": "برنامه‌ریزی و تولید تصاویر و کلیپ‌های سایت متحرک با مدل‌های AI.",
    "nextjs-app-router-patterns": "نکست‌جی‌اس 14+ با App Router و Server Components.",
    "nodejs-best-practices": "اصول توسعه Node.js — انتخاب فریم‌ورک، امنیت و معماری.",
    "notifications": "نوتیفیکیشن اندروید — پوش، لوکال، چنل و FCM.",
    "observability-and-instrumentation": "لاگ، متریک و تریس برای دیدن رفتار پروداکشن.",
    "offline-first": "معماری آفلاین‌اول — کش، سینک و UI خوش‌بینانه.",
    "pdf": "خواندن، ساخت، ادغام، تقسیم و OCR فایل PDF.",
    "perchance-image-gen": "تولید تصویر AI با API پرچانس.",
    "performance": "عملکرد اپ اندروید — ریکامپوزیشن، بیس‌لاین پروفایل و R8.",
    "performance-optimization": "بهینه‌سازی عملکرد فرانت‌اند، بک‌اند و کوئری.",
    "permissions": "مجوزهای زمان اجرای اندروید — دوربین، موقعیت و حافظه.",
    "persian-rtl-design": "قوانین طراحی فارسی‌اول و RTL برای محصولات ناصر.",
    "phone-device-control": "کار با گوشی اندروید از طریق ADB و ابزار مدیریت دستگاه.",
    "planning-and-task-breakdown": "شکستن کار بزرگ به تسک‌های مرتب و قابل‌اجرا.",
    "play-store-release": "فرایند انتشار در پلی‌استور — AAB، امضا و ترک انتشار.",
    "pptx": "ساخت و ویرایش ارائه پاورپوینت.",
    "python-patterns": "اصول توسعه پایتون — فریم‌ورک، تایپ‌هینت و ساختار پروژه.",
    "python-pro": "پایتون 3.12+ مدرن — ناهمگام، uv، ruff و FastAPI.",
    "python-testing-patterns": "استراتژی تست پایتون با pytest و TDD.",
    "recurring_round_promises": "قوانین قول‌دادن در گزارش‌های دوره‌ای — اول اقدام را بررسی کن.",
    "retrofit": "شبکه HTTP با Retrofit و OkHttp در اندروید.",
    "room-database": "دیتابیس محلی Room در اندروید — Entity، DAO و مهاجرت.",
    "rust-anything": "پورت کد به Rust با CLI — از یک تابع تا کل اپ.",
    "rust-best-practices": "نوشتن Rust اصیل، مقاوم و قابل‌نگهداری.",
    "rust-port": "پورت کد C، پایتون یا JS به Rust اصیل.",
    "rust-review": "بازبینی کد Rust — ایدیوم، API و امنیت با گزارش اولویت‌دار.",
    "scroll-film": "بخش فیلم اسکرولی — پخش حرکت دوربین با اسکرول.",
    "security": "امنیت اپ اندروید — Keystore، رمزنگاری و پین گواهی.",
    "security-and-hardening": "سخت‌افزاری کد در برابر آسیب‌پذیری — OWASP و زنجیره تأمین.",
    "security_stop_approval": "توقف فوری وقتی چک امنیتی کاری را متوقف می‌کند.",
    "selfbot-feature-release": "انتشار تریگر جدید برای سلف‌بات تلگرام.",
    "shipping-and-launch": "آماده‌سازی لانچ پروداکشن — چک‌لیست و رول‌بک.",
    "simplify-codebase": "ممیزی ساده‌سازی — حذف کد مرده و پیچیدگی تصادفی.",
    "site-check": "تأیید صفحه وب سه‌بعدی در مرورگرهای واقعی پیش از انتشار.",
    "skill-creator": "ساخت، ویرایش و ارزیابی مهارت جدید.",
    "slack-gif-creator": "ساخت گیف متحرک بهینه برای اسلک.",
    "slides": "ساخت ارائه HTML استراتژیک با Chart.js.",
    "smali_verifyerror_repair": "تعمیر کرش VerifyError در اسمالی — اول لاگ‌کت را بخوان.",
    "software-engineering": "برنامه‌ریزی و پیاده‌سازی تغییرات نرم‌افزاری قابل‌نگهداری.",
    "solina-android": "ساخت اپ‌های سولینا — Compose، Media3، RTL فارسی و وزیری‌متن.",
    "source-driven-development": "استناد به مستندات رسمی پیش از پیاده‌سازی.",
    "spec-driven-development": "نوشتن مشخصات پیش از کدنویسی — PRD و نقشه قابلیت.",
    "stageshow": "ساخت UI تقلبی محصول برای دموی بازاریابی و هیرو.",
    "supabase-android": "اتصال سوپابیس به اندروید با supabase-kt.",
    "superpowers-dispatching-parallel-agents": "اعزام ساب‌ایجنت‌های موازی برای کارهای مستقل.",
    "superpowers-subagent-driven-development": "اجرای پلن با ساب‌ایجنت جدا برای هر تسک.",
    "telegram-integration": "ساخت و اجرای ربات تلگرام با Bot API.",
    "telegram-text-safely": "ارسال امن متن تلگرام — اسکیپ و تست متن خصمانه.",
    "test-driven-development": "توسعه تست‌محور — چرخه قرمز-سبز-بازسازی.",
    "test-value": "بهبود ارزش تست و هزینه بازخورد — تست کند و شکننده.",
    "theme-factory": "تم‌بندی آثار با ۱۰ تم آماده یا تم ساخته‌شده لحظه‌ای.",
    "threejs-scene": "ساخت وب‌سایت سه‌بعدی با three.js — فقط با کد.",
    "tiktok-photo-edit-codes": "ویرایش عکس با کد کوتاه ارسالی در تیک‌تاک.",
    "tool-access-security": "استفاده امن از ابزار، OAuth و رمزها با حداقل دسترسی.",
    "troubleshooting": "عیب‌یابی اتصال DevTools وقتی صفحه یا سرور راه نمی‌افتد.",
    "typescript-expert": "متخصص تایپ‌اسکریپت — تایپ سطح بالا، مونورپو و مهاجرت.",
    "ui-styling": "ساخت UI زیبا با shadcn/ui و Tailwind.",
    "ui-ux-design": "طراحی تجربه محصول — جریان، سیستم طراحی و مشخصات بصری.",
    "ui-ux-pro-max": "هوش طراحی UI/UX — استایل، پالت، فونت و گایدلاین قابل‌جستجو.",
    "using-agent-skills": "کشف و فراخوانی مهارت‌ها — متااسکیل همه مهارت‌ها.",
    "vercel-react-best-practices": "بهینه‌سازی عملکرد ری‌اکت و نکست‌جی‌اس از ورسل.",
    "verify-live-state": "تأیید وضعیت زنده پیش از ادعا — بدون مدرک تازه، ادعای تکمیل نیست.",
    "web-artifacts-builder": "ساخت آرتیفکت HTML پیچیده با React و Tailwind.",
    "web-design-guidelines": "بازبینی UI بر اساس دستورالعمل‌های رابط وب.",
    "webapp-testing": "تست وب‌اپ لوکال با Playwright — اسکرین‌شات و لاگ.",
    "whatsapp-integration": "اتصال واتساپ بیزینس با پلتفرم رسمی.",
    "xlsx": "خواندن، ساخت و ویرایش صفحه‌گسترده اکسل و CSV.",
}


def parse_skill(path):
    """Return (name, description) from a SKILL.md, or (None, '') if unreadable."""
    text = path.read_text(encoding="utf-8")
    name, desc = None, ""
    if text.startswith("---\n"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            try:
                data = yaml.safe_load(parts[1]) or {}
                name = (data.get("name") or "").strip() or None
                desc = (data.get("description") or "").strip()
            except yaml.YAMLError as exc:
                print(f"WARNING: {path}: bad frontmatter: {exc}")
        body = parts[2] if len(parts) >= 3 else text
    else:
        body = text
    if not desc:
        # Derive one line from the first meaningful paragraph of the body.
        for line in body.splitlines():
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("<!--"):
                continue
            desc = line
            break
    return name, desc


def one_line(desc, limit=170):
    """Collapse a description to a single short line for the table."""
    desc = re.sub(r"\s+", " ", desc).strip()
    desc = desc.replace("|", "/")  # keep Markdown tables intact
    if len(desc) <= limit:
        return desc
    # Keep whole sentences while they fit.
    sentences = re.split(r"(?<=[.!?])\s+", desc)
    kept = ""
    for sentence in sentences:
        candidate = f"{kept} {sentence}".strip() if kept else sentence
        if len(candidate) <= limit:
            kept = candidate
        else:
            break
    if kept:
        return kept.rstrip(".") + "."
    return desc[: limit - 1].rstrip() + "…"


def collect():
    """Read every skill folder; fail loudly on anything unassigned or broken."""
    folders = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir())
    entries = []
    problems = []
    for folder in folders:
        skill_file = SKILLS_DIR / folder / "SKILL.md"
        if not skill_file.is_file():
            problems.append(f"{folder}: missing SKILL.md")
            continue
        name, desc = parse_skill(skill_file)
        if not name:
            problems.append(f"{folder}: missing name in frontmatter")
            name = folder
        if name != folder:
            problems.append(f"{folder}: name '{name}' != folder")
        if folder in DESC_OVERRIDE_EN:
            desc = DESC_OVERRIDE_EN[folder]
        if not desc:
            problems.append(f"{folder}: no description anywhere")
            desc = "(no description yet)"
        if folder not in ASSIGN:
            problems.append(f"{folder}: no category assigned in ASSIGN")
        entries.append({
            "name": name,
            "folder": folder,
            "category": ASSIGN.get(folder, "other"),
            "desc_en": one_line(desc),
            "desc_fa": DESCRIPTIONS_FA.get(folder, ""),
        })
    for folder in sorted(set(ASSIGN) - set(folders)):
        problems.append(f"ASSIGN lists '{folder}' but no such folder exists")
    return entries, problems


def table_rows(entries, desc_key):
    lines = []
    lines.append("|  | Skill | What it does |")
    lines.append("|---|---|---|")
    for entry in entries:
        emoji = next(c[1] for c in CATEGORIES if c[0] == entry["category"])
        desc = entry[desc_key] or entry["desc_en"]
        lines.append(f"| {emoji} | [`{entry['name']}`](skills/{entry['folder']}) | {desc} |")
    return lines


def render_en(entries):
    total = len(entries)
    lines = []
    lines.append("# 🧰 Solina Agent Skills")
    lines.append("")
    lines.append('<p align="center">')
    lines.append('  <img src="assets/icon-512.png" alt="Solina Agent Skills icon" width="120" height="120">')
    lines.append("</p>")
    lines.append("")
    lines.append(f"> A practical, security-first collection of **{total} agent skills** for Muse, Claude Code and compatible agents — Android engineering, custom ROMs, design, GitHub, servers, browsers, messaging and more. Every skill is a folder with a `SKILL.md` that teaches the agent exactly when to use it and how.")
    lines.append("")
    lines.append("## 🚀 How to use")
    lines.append("")
    lines.append("1. **Copy one skill** — take a single folder (e.g. `skills/keenable`) into your agent's skills directory, or")
    lines.append("2. **Clone the whole repo** — `git clone https://github.com/Solina-Projects/Solina-Agent-Skills.git` and point your agent at the `skills/` folder.")
    lines.append("")
    lines.append("Each skill follows the [Agent Skills](https://agentskills.io) format: a `SKILL.md` with YAML frontmatter (`name`, `description`) plus task-specific instructions, references and scripts.")
    lines.append("")
    lines.append("## 📚 Skills")
    lines.append("")
    lines.append("Browse by category, or use <kbd>Ctrl</kbd>/<kbd>⌘</kbd>+<kbd>F</kbd> to find a skill by name.")
    lines.append("")
    for key, emoji, title, _fa in CATEGORIES:
        group = [e for e in entries if e["category"] == key]
        if not group:
            continue
        lines.append(f"### {emoji} {title} ({len(group)})")
        lines.append("")
        lines.extend(table_rows(group, "desc_en"))
        lines.append("")
    lines.append("## 🧭 Workflow discipline")
    lines.append("")
    lines.append("The collection includes a Superpowers-derived workflow discipline (from [obra/superpowers](https://github.com/obra/superpowers)): brainstorm first, write a short plan, implement in small verifiable slices with tests, verify before claiming completion, and review after each task. The two dedicated skills are [`superpowers-subagent-driven-development`](skills/superpowers-subagent-driven-development) and [`superpowers-dispatching-parallel-agents`](skills/superpowers-dispatching-parallel-agents); the same discipline is woven into `brainstorming`, `planning-and-task-breakdown`, `incremental-implementation`, `test-driven-development`, `debugging-and-error-recovery`, `verify-live-state`, `code-review-and-quality`, `git-workflow-and-versioning`, `skill-creator` and `using-agent-skills`.")
    lines.append("")
    lines.append("## 🔒 Security notes")
    lines.append("")
    lines.append("- Skills that touch credentials, payments or device control require the user's explicit approval first — nothing is sent or charged on its own.")
    lines.append("- No secrets are stored in this repo. API keys and tokens live in the user's own secure vault or on their server, never in a skill file.")
    lines.append("")
    lines.append("## 🌐 Persian version")
    lines.append("")
    lines.append("The same catalogue in Persian: [README-fa.md](README-fa.md).")
    lines.append("")
    lines.append(f"---\n\n*{total} skills. Generated with `scripts/generate_readme.py` — re-run it after adding a skill.*")
    lines.append("")
    return "\n".join(lines)


def render_fa(entries):
    total = len(entries)
    lines = []
    lines.append('<div dir="rtl">')
    lines.append("")
    lines.append("# 🧰 مهارت‌های ایجنت سولینا")
    lines.append("")
    lines.append('<p align="center">')
    lines.append('  <img src="assets/icon-512.png" alt="Solina Agent Skills icon" width="120" height="120">')
    lines.append("</p>")
    lines.append("")
    lines.append(f"> مجموعه‌ای کاربردی و امن از **{total} مهارت ایجنت** برای Muse، Claude Code و ایجنت‌های سازگار — مهندسی اندروید، رام سفارشی، طراحی، گیت‌هاب، سرور، مرورگر، پیام‌رسان و بیشتر. هر مهارت یک پوشه با فایل `SKILL.md` است که به ایجنت می‌گوید کی و چطور از آن استفاده کند.")
    lines.append("")
    lines.append("## 🚀 نحوه استفاده")
    lines.append("")
    lines.append("۱. **یک مهارت را کپی کن** — یک پوشه (مثلاً `skills/keenable`) را به پوشه مهارت‌های ایجنت خودت ببر، یا")
    lines.append("۲. **کل ریپو را کلون کن** — `git clone https://github.com/Solina-Projects/Solina-Agent-Skills.git` و ایجنت را به پوشه `skills/` وصل کن.")
    lines.append("")
    lines.append("هر مهارت با فرمت [Agent Skills](https://agentskills.io) نوشته شده: یک `SKILL.md` با فرانت‌متر YAML (`name` و `description`) به‌همراه دستورالعمل‌ها، مرجع‌ها و اسکریپت‌های مخصوص آن کار.")
    lines.append("")
    lines.append("## 📚 مهارت‌ها")
    lines.append("")
    lines.append("بر اساس دسته‌بندی مرور کن، یا با <kbd>Ctrl</kbd>/<kbd>⌘</kbd>+<kbd>F</kbd> مهارت را با نامش پیدا کن.")
    lines.append("")
    for key, emoji, _en, title_fa in CATEGORIES:
        group = [e for e in entries if e["category"] == key]
        if not group:
            continue
        lines.append(f"### {emoji} {title_fa} ({len(group)})")
        lines.append("")
        lines.append("|  | مهارت | چه کار می‌کند |")
        lines.append("|---|---|---|")
        for entry in group:
            desc = entry["desc_fa"] or entry["desc_en"]
            lines.append(f"| {emoji} | [`{entry['name']}`](skills/{entry['folder']}) | {desc} |")
        lines.append("")
    lines.append("## 🧭 انضباط گردش کار")
    lines.append("")
    lines.append("این مجموعه انضباط گردش کار برگرفته از [obra/superpowers](https://github.com/obra/superpowers) را دارد: اول طوفان فکری، بعد پلن کوتاه، پیاده‌سازی در برش‌های کوچک قابل‌تأیید با تست، تأیید پیش از ادعای تکمیل، و بازبینی پس از هر تسک. دو مهارت اختصاصی آن [`superpowers-subagent-driven-development`](skills/superpowers-subagent-driven-development) و [`superpowers-dispatching-parallel-agents`](skills/superpowers-dispatching-parallel-agents) هستند؛ همین انضباط در `brainstorming`، `planning-and-task-breakdown`، `incremental-implementation`، `test-driven-development`، `debugging-and-error-recovery`، `verify-live-state`، `code-review-and-quality`، `git-workflow-and-versioning`، `skill-creator` و `using-agent-skills` هم تنیده شده است.")
    lines.append("")
    lines.append("## 🔒 نکات امنیتی")
    lines.append("")
    lines.append("- مهارت‌هایی که با رمز، پرداخت یا کنترل دستگاه سر و کار دارند، اول تأیید صریح کاربر را می‌خواهند — هیچ‌چیز خودبه‌خود ارسال یا شارژ نمی‌شود.")
    lines.append("- هیچ رمزی در این ریپو ذخیره نشده است. کلیدهای API و توکن‌ها در صندوق امن خود کاربر یا روی سرور او می‌مانند، نه در فایل مهارت.")
    lines.append("")
    lines.append("## 🌐 نسخه انگلیسی")
    lines.append("")
    lines.append("همین فهرست به انگلیسی: [README.md](README.md).")
    lines.append("")
    lines.append(f"---\n\n*{total} مهارت. ساخته‌شده با `scripts/generate_readme.py` — پس از افزودن مهارت جدید دوباره اجراش کن.*")
    lines.append("")
    lines.append("</div>")
    lines.append("")
    return "\n".join(lines)


def main():
    entries, problems = collect()
    entries.sort(key=lambda e: (e["category"], e["name"]))
    missing_fa = [e["name"] for e in entries if not e["desc_fa"]]
    for name in missing_fa:
        problems.append(f"{name}: missing Persian description (fell back to English)")

    (ROOT / "README.md").write_text(render_en(entries), encoding="utf-8")
    (ROOT / "README-fa.md").write_text(render_fa(entries), encoding="utf-8")

    # Self-check: every folder appears exactly once across both tables.
    import re as _re
    for fname in ("README.md", "README-fa.md"):
        text = (ROOT / fname).read_text(encoding="utf-8")
        rows = _re.findall(r"^\| [^|]* \| \[`([^`]+)`\]\(skills/([^)]+)\) \|", text, _re.M)
        folders = [r[1] for r in rows]
        if len(rows) != len(entries):
            problems.append(f"{fname}: {len(rows)} table rows, expected {len(entries)}")
        if len(set(folders)) != len(folders):
            problems.append(f"{fname}: duplicate skill rows")
        if set(folders) != {e["folder"] for e in entries}:
            problems.append(f"{fname}: table folders do not match skill folders")

    print(f"Wrote README.md and README-fa.md with {len(entries)} skills.")
    for key, emoji, title, _fa in CATEGORIES:
        count = sum(1 for e in entries if e["category"] == key)
        if count:
            print(f"  {emoji} {title}: {count}")
    for problem in problems:
        print(f"WARNING: {problem}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
