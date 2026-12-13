# راهنمای ارتقای نسخهٔ سفارشی v2ray • PattNG 2.4.5-P81.1

**آخرین بازبینی ۱۳ دسامبر ۲۰۲۶** · ساخت ۱۲ دسامبر ۲۰۲۶ · دو شاخهٔ مستقل · کد واقعی Play Store برابر `4000770`

برای ارتقای بعدی همین فایل را همراه لینک انتشار تازهٔ PattNG به دستیار برنامه‌نویسی بدهید. این گزارش لینک مستقیم سورس، هش‌ها، گواهی عمومی امضا، تفاوت شاخه‌ها و معیارهای پذیرش را در خود دارد. دریافت سورس و زیرماژول‌ها به دسترسی اینترنتی نیاز دارد. برای ساخت APK قابل نصب روی P81.1، امضای نهایی به کلید خصوصی مالک نیاز دارد.

### درخواست آماده برای ارتقای بعدی

> نسخهٔ مرجع تازه را از لینکی که می‌فرستم بررسی کن. ابتدا سورس سفارشی هر دو معماری را طبق بخش ۱ بازیابی کن. اگر در ادامهٔ همین شاخه‌ها تغییر جدیدی از من وجود دارد، آن را حفظ کن. تغییرات مرجع را از تگ P81 تا تگ مقصد روی هر دو شاخه ادغام کن. تمام قراردادهای بخش ۳، اصلاحات توقف و سازگاری اندروید ۹ را نگه دار. کامیت‌های مرجع و سفارشی، پین‌های native و وصله‌ها را بررسی کن. برای هر معماری خروجی Release مستقل با کد بالاتر بساز، تست و lint را اجرا کن، امضا را با گواهی همین گزارش تطبیق بده و موارد آزمون‌نشده را مشخص کن. اگر کلید در دسترس نبود، کار سورس، ساخت و آزمون را کامل کن و برای امضای نهایی از من پشتیبان خصوصی P81 را بخواه. کلید تازه فقط به درخواست صریح من ساخته شود. گزارش و بستهٔ Git همین نسخه را برای ارتقای بعدی به‌روز کن.

## ۱. نقطهٔ شروع قطعی

مبنای مرجع PattNG 2.4.5-P81 با کامیت `a9833ac19c63eecad94b9bac9ae2d95451f802e4` است. این ارتقا روی دو HEAD سفارشی P80.1 انجام شد. [انتشار مرجع P81](https://github.com/patterniha/PattNG/releases/tag/2.4.5-P81)

| خروجی | شاخه | کامیت P81.1 | پایهٔ سفارشی P80.1 | حداقل اندروید |
|---|---|---|---|---|
| `arm64-v8a` | `feature/v2ray-p81` | `68af028ba7a556a6c41fe860a250bc76fbc37fd7` | `00b21de06d4499c983000fdf22c9a8962f6c056c` | Android 10 / API 29 |
| `armeabi-v7a` | `feature/v2ray-p81-armv7-android9` | `5b59fb748647a75eabf1e2426676e2c4905d5dfb` | `ac9357edb1bf2d755ca398d053abeb014b5ac933` | Android 9 / API 28 |

نام برنامه `v2ray`، شناسهٔ بسته `com.v2ray.ang` و کد APKهای Play Store برابر `4000770` است. نام نسخهٔ ARM64 برابر `2.4.5-P81.1` و نام نسخهٔ Android 9 برابر `2.4.5-P81.1-android9` است.

### بازیابی هر دو شاخه

[بستهٔ کامل Git با هر دو شاخه](https://raw.githubusercontent.com/mtpali/PattNG/ff83ecc653716a471f27d2b8d89a7fc883659fd8/PattNG-P81.1.bundle)

**SHA-256** `cb2c6be7caf366c5349cf04d19ad1d979a118400831e24b468ad27697825c0a2`

شاخهٔ `downloads-p81.1` برای فایل‌های دانلود است. سورس هر دو معماری و تاریخچهٔ آن‌ها در فایل bundle قرار دارند. فایل ZIP خودکار GitHub در صفحهٔ انتشار محتوای شاخهٔ دانلود را دارد. برای بازیابی کد از bundle استفاده کنید. در README قدیمی، کنار نام P81 هش P80 و اشاره‌ای به امضای P69.3 باقی مانده است. مقادیر معتبر P81.1 در همین گزارش و Manifest و گواهی APKها ثبت شده‌اند.

در یک پوشهٔ تازه روی Linux اجرا کنید. ابتدا هش فایل را بررسی کنید. اگر نتیجه با مقدار بالا فرق دارد، دانلود را بررسی کنید.

```bash
set -eu
curl -fL --retry 3 'https://raw.githubusercontent.com/mtpali/PattNG/ff83ecc653716a471f27d2b8d89a7fc883659fd8/PattNG-P81.1.bundle' -o PattNG-P81.1.bundle
echo 'cb2c6be7caf366c5349cf04d19ad1d979a118400831e24b468ad27697825c0a2  PattNG-P81.1.bundle' | sha256sum -c -
git clone -b feature/v2ray-p81 PattNG-P81.1.bundle PattNG
git -C PattNG bundle verify ../PattNG-P81.1.bundle
git -C PattNG remote rename origin snapshot
git -C PattNG remote add origin https://github.com/mtpali/PattNG.git
git -C PattNG remote add pattng https://github.com/patterniha/PattNG.git
git -C PattNG fetch origin
git -C PattNG fetch --no-tags pattng refs/tags/2.4.5-P81:refs/tags/2.4.5-P81
git -C PattNG worktree add -b feature/v2ray-p81-armv7-android9 ../PattNG-Android9 snapshot/feature/v2ray-p81-armv7-android9
git -C PattNG rev-parse HEAD 'HEAD^{tree}' '2.4.5-P81^{commit}'
git -C PattNG-Android9 rev-parse HEAD 'HEAD^{tree}'
git -C PattNG fsck --full --no-dangling
```

هر دو HEAD و tree را با بخش ماشین‌خوان بررسی کنید. برای هر شاخه، اگر شاخهٔ جدیدتری در مخزن کاربر هست، با `git log --left-right` و `git merge-base --is-ancestor` نسبت آن را با HEAD ثبت‌شده بسنجید. تغییراتی را که فقط در یک سمت وجود دارند پیش از ادغام بررسی کنید. برای هر معماری از مبنای متناظر یک شاخهٔ تازه بسازید. زیرماژول‌ها هنگام ساخت از مخزن‌های ثبت‌شده در `.gitmodules` دریافت می‌شوند.

### رفتار P81.1 هنگام قطع و خروج

- دکمهٔ **Stop** اعلان به گیرندهٔ صریح برنامه می‌رسد. درخواست توقف از همان ابتدا به سرویس ارسال می‌شود. سپس راه‌اندازی‌های صف‌شده نامعتبر می‌شوند و در صورت نبود گیرندهٔ فعال، درخواست توقف از مسیر سرویس‌های Android هم انجام می‌گیرد.
- ویجت از همان مسیر توقف استفاده می‌کند. در وضعیت نامشخص daemon، ویجت فرمان توقف می‌فرستد تا لمس آن اتصال تازه‌ای نسازد. واگذاری شبکه و تلاش بازاتصال با ورود به وضعیت توقف امکان آغاز نشست جدید را از دست می‌دهند.
- حذف وظیفهٔ اصلی از **Recent Apps** پاک‌سازی سرویس و نشست Hotspot را آغاز می‌کند. بازگشت عادی به صفحهٔ خانه و پایان وظیفهٔ کوتاه میانبر VPN رفتار جداگانه دارند. حالت‌های VPN، proxy-only و Root مسیرهای پاک‌سازی خودشان را دارند. نام فرایند این سرویس‌ها در Manifest نسخهٔ P81.1 پسوند `:daemon` دارد.
- سفارشی‌سازی‌های P80.1 مبنای ادغام‌اند. حفظ GUID و مصرف در تازه‌سازی اتصال معادل، رفتار سربرگ‌ها، ترتیب منوها، پشتیبان‌گیری محلی و دو اصلاح Geo در سورس باقی‌اند. تغییرات مرجع P81 برای صفحه‌های اشتراک و فایل‌های جانبی Android TV، Root و ابزار ساخت تطبیق داده شدند.

زمان قطع روی دستگاه اندازه‌گیری نشده است. در این نسخه، ویجت برای پرس‌وجوی وضعیت تا ۱۵۰۰ میلی‌ثانیه فرصت دارد. مسیر اعلان مستقیماً درخواست توقف می‌دهد. مهلت اضطراری daemon در VPN و proxy-only چهار ثانیه و در Root برای پاک‌سازی قواعد ۶۵ ثانیه است. پاک شدن وظیفه از Recent Apps از مسیر `onTaskRemoved` پیگیری می‌شود. در تست عملی، وضعیت تونل و سرویس را مستقل از فرایند کش‌شدهٔ Android و زمان‌بندی کارهای اشتراک بررسی کنید.

## ۲. تاریخچه تا P80.1

| نسخه | سورس / کامیت | تغییرات و شواهد ثبت‌شده |
|---|---|---|
| P69.1 / P69.2 | بستر واردشدهٔ PattNG `2.3.13-P69` در `bb118c9d`، سپس P69.2 در `42b93993` | اضافه‌شدن AmneziaWG، ساخت ARM64، اصلاح ارجاع‌های GeoIP، ثبت مصرف، حفظ GUID، کنترل شروع و توقف، ویژگی‌های اشتراک و هویت `v2ray`. جایگزینی آیکون و تم OLED در این دوره آغاز شد. |
| `2.3.13-P69.3` | `feature/v2ray-awg-controls`، `0674332eb53937862470b30693e232dfbb2c987f` | ساده‌سازی منوها، اعداد مصرف و انقضا، حذف WebDAV و اتصال خودکار در بوت، یک میانبر شفاف VPN، بهبود Per-app settings و نام‌گذاری اشتراک. کد APK `4000756`. کلید امضا نسبت به P69.2 تغییر کرد. [CI](https://github.com/mtpali/PattNG/actions/runs/40490579234) |
| `2.4.4-P78.1` | `feature/v2ray-p78`، `ce423123c4c717bf48d3e08c43b32065c7c47561` | انتقال سفارشی‌سازی‌های P69.3 به P78، تطبیق وصلهٔ AWG با revision جدید Xray، حفظ ویژگی‌های اشتراک و کنترل سرویس. کد APK `4000764`. ۱۰۹۳ آزمون واحد در هر flavor. [CI](https://github.com/mtpali/PattNG/actions/runs/47439076861) |
| `2.4.4-P78.2` | `ddd940dda72f97789a7bfc41384a20e157d2dc28` | حذف دکمهٔ قلب Donate، دیالوگ و منابع اختصاصی آن. حذف اشتراک و کانفیگ‌ها با دولمس، حفظ موقعیت نوار و انتخاب همسایه بعد از حذف سربرگ فعال. افزودن سه فایل Geo به APK. کد APK `4000765`. خطای شروع VPN روی گوشی باقی ماند و در P78.3 اصلاح شد. [CI](https://github.com/mtpali/PattNG/actions/runs/47484473015) |
| `2.4.4-P78.3` | `4eaa0212a8fc03c456d11080d55363ab9918106b` | جایگزینی hard link برای نصب Geo با فایل موقت و rename اتمی، قفل مشترک ناشران و آماده‌سازی فایل‌ها از خود daemon پیش از Xray. کد APK `4000766`. کاربر تأیید کرد که روشن‌شدن VPN روی گوشی‌اش درست شد. [CI](https://github.com/mtpali/PattNG/actions/runs/47497847030) |
| `2.4.4-P78.4` | `1d4ccd90b650a0c25e99040b36d7724eed383bd0` و `ebfb9e993890875f005f3ccfbacad8c6a5d05ea3` | استفادهٔ واقعی از cache اشتراک، تغییر صفحهٔ مستقیم، شمارندهٔ lifecycle-aware در موبایل و TV، یک parse برای دادهٔ مصرف Xray و حذف پرس‌وجوی تکراری وضعیت در توقف. Logcat به Drawer برگشت. بهینه‌سازی یکپارچهٔ منابع R8 و فشرده‌سازی نهایی APK، حجم را از ۴۵٫۳۷ به ۴۵٫۰۳ MiB رساند. کد APK `4000767`. اندازه‌گیری زمان تعامل روی گوشی ثبت نشد. [CI](https://github.com/mtpali/PattNG/actions/runs/47506780713) |
| `2.4.5-P79.1` | `feature/v2ray-p79`، `33b7841a6c709498cfe83359c5444d6f0ee0d046` | ارتقا به P79، حل تداخل صفحهٔ اصلی و به‌روزرسانی اشتراک‌ها، نگه‌داشتن منوی سفارشی و انتخاب اولیهٔ اشتراک فعال در دیالوگ جدید. نسخهٔ ARM64 روی API 29 باقی ماند. کد APK `4000768`. [CI](https://github.com/mtpali/PattNG/actions/runs/47557526219) |
| `2.4.5-P79.1-android9` | `feature/v2ray-p79-armv7-android9`، `3cd30ae83cea81adac1e3cf26206a5ec6c0d9e64` | شاخهٔ مستقل ARMv7 / API 28. سازگاری APIهای VPN و ساخت مجدد AWG، HEV و Aether برای اندروید ۹. برای این خروجی کلید جدید صادر شد و بعداً ARM64 همان نسخه نیز با همان کلید امضا شد. کد APK `4000768`. [CI](https://github.com/mtpali/PattNG/actions/runs/47557930943) |
| `2.4.5-P80.1` و `2.4.5-P80.1-android9` | `00b21de0` و `ac9357ed` | تغییر P80 در gitlink زیرماژول AndroidLibXrayLite اعمال شد. Xray فایل‌های Geo عوض‌شده را در شروع بعدی بازمی‌خواند. تست‌های wrapper روی هستهٔ وصله‌شدهٔ AWG به CI اضافه شدند. هر دو APK با یک کلید تازهٔ مشترک P80 امضا شدند. کد APK `4000769`. |

| تگ مرجع | SHA مرجع | نقش در ارتقا |
|---|---|---|
| `2.3.13-P69` | `3b657ff297fbc6570d65a2f4508c59e13f198131` | مبنای اولیهٔ واردسازی |
| `2.4.4-P78` | `79e2b783a692e8926a2060bfa4e1dafcf11cbfba` | مبنای تطبیق کامل P78 |
| `2.4.5-P79` | `1c24df0e73e8199e864314c90a008c258ce2a830` | مبنای به‌روزرسانی Kotlin/Compose، دیالوگ اشتراک و اصلاحات TV |
| `2.4.5-P80` | `3b6e3e8c1b5a3c204e1342da312a1d81102c35af` | مبنای پیشین همراه با اصلاح بازخوانی Geo |

در مهاجرت P79 از diff میان تگ‌های مرجع P78 و P79 برای ادغام سه‌طرفه روی شاخهٔ کاربر استفاده شد. تداخل‌ها در منو، pager، TV، متن‌ها و به‌روزرسانی سریع اشتراک با حفظ رفتار سفارشی حل شدند. اختلاف مستقیم P79 تا P80 در مخزن مرجع فقط gitlink زیرماژول AndroidLibXrayLite بود. در نسخهٔ سفارشی P80، علاوه بر gitlink، پین APK مرجع، کلیدهای cache، آزمون wrapper، CI، نسخه و README تغییر کردند. مقایسهٔ HEAD هر شاخهٔ سفارشی P80 با والد P79 نشان داد که `V2rayNG/app/src/` و `core/patches/` در این گام تغییر نکرده‌اند.

## ۳. قراردادهای رفتاری برای نسخهٔ بعد

### ۳.۱. صفحهٔ اصلی و سربرگ‌های اشتراک

- هویت هر گروه در UI و ذخیره‌سازی بر مبنای ID اشتراک است. `All` با ID خالی محافظت می‌شود. فهرست سرورها بر مبنای GUID کار می‌کند.
- در موبایل، دو لمس سریع روی عنوان یک اشتراک، خود اشتراک و کانفیگ‌های آن را حذف می‌کند. نگه‌داشتن عنوان، منوی اشتراک را باز می‌کند. حذف از منوی نگه‌داشتن مسیر تأیید دارد. حذف گروهِ پروفایل انتخاب‌شده در صورت لزوم سرویس را از مسیر موجود متوقف می‌کند.
- تغییر فهرست گروه‌ها پس از حذف باید موقعیت نوار افقی را تا حد ممکن حفظ کند. اگر گروه فعال حذف شد، نزدیک‌ترین گروه باقی‌مانده انتخاب می‌شود. کلیدهای ثابت گروه در Compose، `resolveSelectedGroup`، تراز pager با ID و guard گزارش صفحهٔ settle شده را حفظ کنید. کشیدن سربرگ برای تغییر ترتیب حذف شده و جابه‌جایی چپ و راست از منوی گروه باقی است.
- `groupDataCache` در مراجعه به گروه بارگیری‌شده واقعاً استفاده می‌شود. refresh صریح و خبر `ServersChanged` مسیر خواندن تازه دارند. منطق جلوگیری از اعمال نتیجهٔ قدیمی پس از move، جست‌وجو یا refresh را حفظ کنید. شمارندهٔ سربرگ به‌صورت `StateFlow<Int>` در ViewModel ساخته و در موبایل و TV با lifecycle جمع می‌شود.
- Locate selected configuration در موبایل دکمهٔ کوچک بالای FAB است. عملیات locate به GUID و ID گروه متکی است. تست Real delay، مرتب‌سازی، رجوع بعد از ویرایش و pull-to-refresh در مسیرهای موجود کار می‌کنند.
- Rename Configs در منوی گروه با پیشوند اختیاری می‌ماند. پیشوند خالی یا فقط فاصله نام‌های `1`، `2` و ... می‌سازد. عملیات چندرکوردی rollback دارد.
- اشتراک بی‌عنوان در تک‌ورود `sub` و در ورود دسته‌ای `sub 1`، `sub 2` و ... می‌گیرد. نام صریح محفوظ است و نام‌گذاری جدید با نام‌های موجود برخورد نمی‌کند. نام قدیمی اشتراک با migration ظاهری بازنویسی نمی‌شود.
- دیالوگ P79 برای به‌روزرسانی پیشرفته از صفحهٔ اصلی، گروه فعال را به‌صورت پیش‌فرض انتخاب می‌کند. حالت `All` انتخاب چندگروهی را پشتیبانی می‌کند. مسیر مستقیم refresh گروه، جلوگیری از اجرای هم‌زمان تکراری و تطبیق هویت پروفایل‌ها را نگه دارید.
- دکمهٔ قلب Donate، دیالوگ، عملیات و drawable/رشته‌های اختصاصی آن در UI سفارشی حذف شدند. مجوزها و اعتبارهای پروژهٔ مرجع در README جداگانه‌اند.

### ۳.۲. ترتیب منوهای موبایل

| جایگاه | منوی سه‌نقطهٔ اصلی | Drawer از بالا به پایین |
|---|---|---|
| ۱ | Delete configs | Subscriptions |
| ۲ | Delete duplicate configs | Per-app settings |
| ۳ | Delete invalid configs | Routing Settings |
| ۴ | Reset usage | Asset files |
| ۵ | Export configs to clipboard | Logcat |
| ۶ | Test real delays | Settings |
| ۷ | Sort by test results | Backup & Restore |
| ۸ | Update subscription | VPN Hotspot |
| ۹ |  | Root mode |

Drawer موبایل بین گزینه‌ها جداکننده دارد. Rename Configs در منوی نگه‌داشتن سربرگ است. Restart service از منوی سه‌نقطهٔ موبایل حذف شده و مسیر داخلی restart و کنترل TV جدا هستند. تست اختصاصی TCP delays از منو و مسیر اجرا حذف شده و بعضی فیلدهای قدیمی IPC ممکن است برای سازگاری خواندن باقی باشند. ترتیب و اجزای TV قرارداد جداگانه دارند.

### ۳.۳. هویت، مصرف، داده و پشتیبان

- UI انگلیسی است و `localeFilters` روی `en` است. نام برنامه `v2ray`، عنوان کاشی/میانبر `VPN`، تم شب OLED و مقیاس نشان آیکون تطبیقی `0.8` است. در صورت اجرای مولد آیکون، مقیاس foreground نهایی را دوباره بررسی کنید. فقط میانبر Switch با تصویر شفاف VPN حفظ شده است.
- رنگ پویای Material، نمایش دو ستونی، اتصال خودکار هنگام بوت، صفحهٔ system VPN settings و راهنمای اضافی از رابط سفارشی حذف شدند. وجود `RECEIVE_BOOT_COMPLETED` در Manifest ادغام‌شده می‌تواند ناشی از WorkManager باشد.
- مصرف upload و download در دادهٔ داخلی جدا و به GUID وابسته‌اند. در UI یک حجم مجموع نمایش داده می‌شود و مصرف صفر استفاده‌نشده خروجی اضافه ایجاد نمی‌کند. شمارندهٔ منطقی برای outbound سفارشی و اعضای بالانسر حفظ می‌شود و ترافیک hop زنجیره دوبار شمرده نمی‌شود. generation پس از Reset usage جلوی برگشت دادهٔ قدیمی daemon را می‌گیرد.
- تازه‌سازی اشتراک برای اتصالِ معادل، GUID و مصرف قبلی را حفظ می‌کند. تغییر واقعی اتصال می‌تواند GUID تازه بسازد. ذخیرهٔ چندرکوردی هم‌زمان با عملیات دیگر باید از lock و rollback موجود استفاده کند.
- انقضای اشتراک در کارت صرفاً تعداد روزهای باقی‌مانده است. روز ناقص رو به بالا گرد می‌شود و زمان گذشته یا حال صفر است. بدون expiry عدد مخفی است. clock مشترک ViewModel هنگام مشاهده هر دقیقه به‌روز می‌شود.
- Local Backup & Restore باقی است و کار فایل روی IO انجام می‌شود. پاک‌سازی WebDAV به تنظیمات بازنشسته محدود است. تنظیمات فعال، پروفایل، اشتراک و مصرف باید در migration حفظ شوند. ساختار MMKV و DTOهای سریال‌شده بخشی از سازگاری با نسخه‌های قدیمی هستند.
- Per-app settings از دادهٔ سبک ApplicationInfo و بارگذاری محدود و cache نام برنامه‌ها استفاده می‌کند. تغییر APK، زبان، label یا حذف برنامه باید در بارگذاری بعدی منعکس شود.

### ۳.۴. VPN، AmneziaWG، Root و Hotspot

- daemon با نام `:daemon` منبع وضعیت واقعی اتصال است. درخواست‌های شروع و توقف از `LauncherManager` و IPC موجود عبور می‌کنند. حالت VPN، proxy-only و root جداگانه حفظ می‌شوند. کنترل start لغوشده، stop حین start، پاک‌سازی پس از خطا، watchdog و جلوگیری از restart ناخواسته در رقابت با stop را در ارتقا حفظ کنید.
- `CoreVpnService` مالک interface و socket protection است. HEV در VPN از JNI و در Root از باینری جدا استفاده می‌کند. NetworkMonitor و AWG wake recovery برای خواب، آماده‌شدن شبکه و handover تابع مالک و lifecycle نشست‌اند.
- Root mode در Drawer زیر VPN Hotspot آمده است. مالکیت نشست اشتراک شبکه، آزادسازی بر اساس lifecycle و پاک‌سازی قواعد ارتباطی از بخش `root/` پیگیری می‌شود.
- import و export قالب INI و URI WireGuard/AmneziaWG، DNS داخل پروفایل و پارامترهای AWG از جمله مقدار صفر و بازه‌ها باید حفظ شوند. دو وصلهٔ AWG و S4، تولید descriptorهای proto و هستهٔ سفارشی داخل AAR لازم‌اند.
- Policy Group، Balancer و Proxy Chain حفظ شده‌اند. تبدیل aliasهای قدیمی compact GeoIP محدود به موارد شناخته‌شدهٔ P69، مانند CN/private، است. ارجاع‌های سفارشی، DNS، selector و fallback باید دست‌نخورده بمانند.

### ۳.۵. دو اصلاح مستقل Geo

| اصلاح | علت تاریخی و رفتار فعلی | محل پیگیری |
|---|---|---|
| آماده‌سازی اولیه از P78.3 | P78.2 فایل‌ها را در APK داشت اما Android عملیات `Files.createLink` را با `AccessDeniedException` رد می‌کرد. Xray در `geoip:private` با `stat .../app_assets/geoip.dat: no such file or directory` متوقف می‌شد. اکنون فایل موقت در همان دایرکتوری ساخته و با `ATOMIC_MOVE` منتشر می‌شود. قفل بین‌فرآیندی جلوی رقابت نویسندگان را می‌گیرد و فایل سفارشی موجود هنگام نصب دادهٔ همراه حفظ می‌شود. خود daemon پیش از شروع Xray فایل‌های غایب را آماده می‌کند. | `SettingsManager.installBundledGeoFiles`، `publishAssetFile`، فراخوانی `SettingsManager.ensureBundledGeoFiles` در `CoreServiceManager.launchCore`، `UserAssetViewModel` و `BundledGeoFilesTest` |
| بازخوانی پس از به‌روزرسانی در P80 | وقتی فایل‌های `.dat` عوض می‌شدند، cache دادهٔ Xray در همان فرایند می‌توانست تا بعد از restart هسته نیز دادهٔ پیشین را نگه دارد. wrapper جدید اندازه و زمان تغییر فایل‌ها را بررسی می‌کند و در شروع بعدی registryهای Geo را بازخوانی می‌کند. آزمون مرجع، عوض‌شدن داده در فایل هم‌اندازه و تغییر نتیجهٔ مسیر را کنترل می‌کند. | gitlink اولیهٔ P80 و پین جدید P81 در جدول وابستگی‌ها، `libv2ray_geodata.go`، `libv2ray_geodata_test.go` و `reloadGeodataIfChanged` داخل `libgojni.so` |

سه فایل همراه `geoip.dat`، `geosite.dat` و `geoip-only-cn-private.dat` هستند. باندل همچنین `psiphon_servers.dat` و stamp آن را دارد. در عیب‌یابی خطای `Failed to start service`، از **Asset files → Logcat** در Drawer موبایل استفاده کنید. Logcat با بازشدن صفحه، پیام‌های `GoLog`، `com.v2ray.ang`، `AndroidRuntime` و `System.err` را روی IO می‌خواند. پیش از اشتراک لاگ، آدرس‌ها، لینک اشتراک و رمز و کلید را پاک کنید. رخداد تاریخی `Root service handoff rejected` در لاگ قدیمی یک تلاش جدا بود و رفع آن به‌طور مستقل ثبت نشده است.

## ۴. مسیرهای اصلی سورس

پیشوند فایل‌های Kotlin در جدول `V2rayNG/app/src/main/java/com/v2ray/ang/` است.

| قسمت | فایل‌ها یا پوشه‌های کلیدی |
|---|---|
| Gesture، pager، منو و Locate | `ui/mobile/main/component/MainGroupTab.kt`، `MainScreen.kt`، `MainServerPager.kt`، `MainBottomBar.kt`، `MainImportMenu.kt`، `MainDrawer.kt`، `MainCustomization.kt` |
| وضعیت UI و دسترسی به دادهٔ اصلی | `vm/MainViewModel.kt`، `vm/MainRepository.kt`، `vm/MainDataSource.kt`، `ui/mobile/main/MainContract.kt`، `ui/mobile/main/MainActivity.kt` |
| اشتراک، نام و refresh | `handler/AngConfigManager.kt`، `SubscriptionProfiles.kt`، `SubscriptionMutation.kt`، `ProfileBatchRenamer.kt`، `vm/SubscriptionUpdateViewModel.kt`، `ui/mobile/compose/SubscriptionUpdateDialog.kt` |
| مصرف و تاریخ انقضا | `core/ProfileTrafficCounter.kt`، `dto/entities/ProfileTraffic.kt`، `handler/MmkvManager.kt`، `ui/mobile/main/component/MainSubscriptionInfo.kt` |
| AWG و ساخت config | `fmt/WireguardFmt.kt`، `dto/entities/ProfileItem.kt`، `dto/V2rayConfig.kt`، `core/CoreConfigManager.kt`، `core/CoreOutboundBuilder.kt` |
| فایل‌های Geo | `handler/SettingsManager.kt`، `vm/UserAssetViewModel.kt`، `ui/mobile/UserAssetActivity.kt`، `core/CoreServiceManager.kt` و زیرماژول `AndroidLibXrayLite` |
| lifecycle و IPC | `core/LauncherManager.kt`، `core/ServiceToggle.kt`، `helper/MessageHelper.kt`، `service/ServiceLifecycle.kt`، `service/CoreVpnService.kt`، `CoreProxyOnlyService.kt`، `CoreRootService.kt`، `NetworkMonitor.kt`، `AwgWakeRecovery.kt` |
| Root، Hotspot و HEV | `root/HotspotSession.kt`، `RootRuntimeGuard.kt`، `RootLanSharing.kt`، `RootProxyManager.kt`، `service/TProxyService.kt` |
| Logcat، پشتیبان، Per-app | `ui/mobile/LogcatActivity.kt`، `vm/LogcatViewModel.kt`، `ui/mobile/BackupActivity.kt`، `vm/BackupViewModel.kt`، `vm/PerAppProxyViewModel.kt`، `util/AppManagerUtil.kt` |
| ظاهر، میانبر و زبان | `handler/AppLocaleManager.kt`، `ui/mobile/compose/Theme.kt`، `service/QSTileService.kt`، `receiver/WidgetProvider.kt`، `ui/shortcut/ScSwitchActivity.kt`، منابع `res/xml/shortcuts.xml` و `res/drawable/ic_launcher_foreground.xml` |
| ساخت، پین‌ها و R8 | `.github/workflows/build.yml`، `scripts/prepare_native.py`، `scripts/build-amnezia-libv2ray.sh`، `core/patches/`، `compile-hevtun.sh`، `compile-aether.sh`، فایل‌های Gradle و `app/proguard-rules.pro` |

مسیرهای تکمیلی و اثر دقیق حذف و اضافه در پیوست انتهای گزارش آمده است.

## ۵. روش انتقال به انتشار بعدی

۱. تگ و SHA لینک کاربر را در مخزن مرجع تأیید کنید. پین‌های خانوادهٔ P81.1 در این فایل، مبنای مقایسه‌اند. از آخرین تگ مورد درخواست برای SHA مقصد استفاده کنید. در هر دو شاخه، دستورالعمل‌های ریشه و دستورالعمل‌های مسیرهای service و ui را مطالعه کنید.

۲. در شاخهٔ کاری تازه و تمیز، متغیر `PATTNG_NEW_TAG` را به تگ تأییدشدهٔ مقصد تنظیم کنید. سورس سفارشی در ابتدا از یک import ایجاد شده است. اختلاف دو تگ مرجع روش قابل بازبینی انتقال تغییرات است. قبل از اعمال وصله، تغییرات workflow، زیرماژول‌ها، منابع حذف‌شده و کدهای مشترک را بازبینی کنید.

```bash
git fetch --no-tags pattng "refs/tags/$PATTNG_NEW_TAG:refs/tags/$PATTNG_NEW_TAG"
git log --oneline "2.4.5-P81..$PATTNG_NEW_TAG"
git diff --stat 2.4.5-P81 "$PATTNG_NEW_TAG"
git diff --submodule=short 2.4.5-P81 "$PATTNG_NEW_TAG" -- AndroidLibXrayLite aether hev-socks5-tunnel
git diff --binary --full-index 2.4.5-P81 "$PATTNG_NEW_TAG" > ../pattng-upgrade.patch
git apply --3way --index ../pattng-upgrade.patch
git status --short
```

۳. در صورت تداخل، هر فایل را با سه نسخهٔ مبنای مرجع، سفارشی و مرجع جدید مقایسه کنید. پس از حل تداخل فقط مسیرهای مربوط را stage کنید. نتیجهٔ `git diff --cached --check`، فهرست حذف‌ها و مقایسهٔ نهایی با تگ مقصد را بررسی کنید. در شاخهٔ دوم همین روند را با حفظ تفاوت‌های پیوست تکرار کنید. پس از تغییر gitlink، HEAD شاخهٔ محلی را پیش از اجرای `prepare_native.py` به‌روز کنید، چون این اسکریپت پین‌ها را از HEAD می‌خواند.

۴. برای پین تازه، SHA-256 فایل رسمی هر معماری، URL و REVISIONS در `scripts/prepare_native.py`، ورودی‌های cache و شاخهٔ workflow، راهنما و نسخه را هماهنگ کنید. اسکریپت `scripts/build-amnezia-libv2ray.sh` باید دو وصلهٔ `core/patches/` را با `--fuzz=0` اعمال کند. سازگاری فیلدهای protobuf، تولید descriptor، AWG v3، S4، DNS داخل پروفایل، WireGuard، MASQUE و بازخوانی Geo را روی پین جدید کنترل کنید.

۵. در ARMv7 گاردهای API 29 برای `getConnectionOwnerUid`، metering و HTTP proxy را نگه دارید. کد پایهٔ نسخهٔ بعدی حداقل ۷۷۱ است، مشروط به اینکه هیچ نسخهٔ بالاتری منتشر نشده باشد. کد واقعی Play Store برابر ۴٬۰۰۰٬۰۰۰ به‌علاوهٔ کد پایه است. برای F-Droid، فرمول `5000000 + 100 * baseVersionCode + abiVersionCode` را با تنظیمات همان شاخه تطبیق دهید.

## ۶. پین‌ها و ساخت

| جزء | نسخه یا کامیت |
|---|---|
| AndroidLibXrayLite | `a274c105d2cdd0155780754c7242b5072a2aaf46` |
| Xray | `github.com/patterniha/xray-core v0.0.0-20261209081359-6de03d0cd7fd` |
| HEV | `74a76b9eca60f34b72f333f8664d353a0c9adf20` |
| Aether | `d58f9d568083129ce2c767c85054021eb3ee6a38` |
| ابزار ساخت اندروید | JDK 21، Gradle 9.9.3، AGP 9.5.3، SDK 37.1، NDK `30.0.16248370` |

AAR هستهٔ Xray و AmneziaWG و HEV برای هر دو معماری ساخته شدند. وصلهٔ AmneziaWG با پین جدید Xray تطبیق داده شد. هر دو باینری ARMv7 با API هدف ۲۸ ساخته شدند. ساخت محلی Aether ARMv7 در `boring-sys` با خطای bindgen متوقف شد. باینری Aether آمادهٔ آزمون بسته‌بندی ARMv7 از CI نسخهٔ P80.1 با همان پین سورس Aether بازیابی شد. این باینری ELF32/ARM و دارای یادداشت Android API 28 است. SHA-256 آن `9245b397ced22636fa884e65fd294a0b37407bba26de92c117ae0878d485b353` است.

| ورودی رسمی P81 | SHA-256 پیش از استخراج |
|---|---|
| ARM64 | `636dca17b549a37ed62e65a3c2f65ee7587d4f020423b092e970d928eb0e4fb7` |
| ARMv7 | `54ae188139c6e99e653e5a452fef3d98bf39fb3442523096bba6956d3e7263e3` |

نسخه‌های P81 شامل Kotlin 2.5.0، Compose BOM 2026.12.00، Build Tools 37.0.0 و AmneziaWG v3.1.20260828 است. هر معماری را در پوشهٔ کاری خودش بسازید. در ابتدای مراحل، متغیرهای محیطی را برای همان معماری تنظیم کنید.

در شاخهٔ درست، JDK 21، Android SDK، Go، Python 3.11 یا بالاتر، Bash، Make و `protoc` را آماده کنید. برای آزمون ARM روی میزبان x86 به `qemu-user` و برای ساخت Aether در شاخهٔ ARMv7 به Rust/Cargo و ابزارهای ساخت C/C++ نیاز است. مسیر SDK باید در `ANDROID_HOME` تنظیم شده باشد.

```bash
git submodule update --init --recursive
git ls-tree HEAD AndroidLibXrayLite aether hev-socks5-tunnel

sdkmanager 'platforms;android-37.1' 'build-tools;37.0.0' 'platform-tools' 'ndk;30.0.16248370'
export ANDROID_NDK_HOME="$ANDROID_HOME/ndk/30.0.16248370"
export NDK_HOME="$ANDROID_NDK_HOME"
export PATTNG_NATIVE_CACHE="$PWD/.native-cache"
mobile_version=$(awk '$1 == "golang.org/x/mobile" { print $2; exit }' AndroidLibXrayLite/go.mod)
go install "golang.org/x/mobile/cmd/gomobile@$mobile_version"
go install "golang.org/x/mobile/cmd/gobind@$mobile_version"
export PATH="$(go env GOPATH)/bin:$PATH"
gomobile init
```

فرمان‌های زیر را از ریشهٔ مخزن شاخهٔ **ARM64** اجرا کنید.

```bash
export ABI_FILTERS=arm64-v8a
python3 scripts/prepare_native.py
AWG_TEST_ARM64=1 bash scripts/build-amnezia-libv2ray.sh "$PATTNG_NATIVE_CACHE/awg/libv2ray.aar"
cp "$PATTNG_NATIVE_CACHE/awg/libv2ray.aar" V2rayNG/app/libs/libv2ray.aar
GNUMAKE=make bash compile-hevtun.sh
cp -r libs/. V2rayNG/app/libs/
```

فرمان‌های زیر را از ریشهٔ مخزن شاخهٔ **ARMv7 و Android 9** اجرا کنید.

```bash
export ABI_FILTERS=armeabi-v7a
python3 scripts/prepare_native.py
AWG_TEST_ARMV7=1 bash scripts/build-amnezia-libv2ray.sh "$PATTNG_NATIVE_CACHE/awg/libv2ray.aar"
cp "$PATTNG_NATIVE_CACHE/awg/libv2ray.aar" V2rayNG/app/libs/libv2ray.aar
GNUMAKE=make bash compile-hevtun.sh
cp -r libs/. V2rayNG/app/libs/
rustup target add armv7-linux-androideabi
bash compile-aether.sh
cp -r libs-aether/. V2rayNG/app/libs/
```

در شاخهٔ ARMv7، gomobile باید `-target=android/arm -androidapi 28` باشد، HEV روی `APP_PLATFORM=android-28` ساخته شود و Aether با NDK و linker هدف API 28 بازسازی شود. APK رسمی مرجع ARMv7 به‌تنهایی جایگزین این مرحله نیست. Android 9 API مخصوص تنظیم metering و HTTP proxy روی interface VPN و قابلیت یافتن UID مالک اتصال از `ConnectivityManager.getConnectionOwnerUid` را ندارد. guardهای API 29 در `CoreVpnService` و `CoreServiceManager` باید حفظ شوند. انتخاب برنامه‌های مجاز/مستثنا در `VpnService.Builder` مسیر جداگانه دارد.

### Gradle و کنترل خروجی

```bash
cd V2rayNG
printf 'sdk.dir=%s\n' "$ANDROID_HOME" > local.properties
chmod +x gradlew
./gradlew \
  :app:testPlaystoreDebugUnitTest :app:compilePlaystoreDebugKotlin \
  :app:assemblePlaystoreDebug :app:assemblePlaystoreRelease :app:lintPlaystoreDebug \
  :app:testFdroidDebugUnitTest :app:compileFdroidDebugKotlin \
  :app:assembleFdroidDebug :app:lintFdroidDebug \
  -PABI_FILTERS="$ABI_FILTERS" --no-daemon
```

CI ابتدا تعدادی آزمون هدفمند اجرا می‌کند و بعد هر دو flavor را می‌سازد و lint می‌گیرد. APK release بدون امضا در `V2rayNG/app/build/outputs/apk/playstore/release/` تولید می‌شود. فایل‌های تولیدشدهٔ `libs/`، `app/libs/` و دادهٔ stage شده را به‌صورت دستی جایگزین یا وارد Git نکنید.

- R8 با `isMinifyEnabled` و `isShrinkResources` و پیکربندی optimize فعال است. از P78.4 گزینهٔ صریحی که optimized resource shrinking را خاموش می‌کرد حذف شد. قواعد Gson/JSON و JNI و گزارش‌های mapping و usage نگه داشته شوند. `jniLibs.useLegacyPackaging = true` به استخراج باینری‌هایی که از `nativeLibraryDir` اجرا می‌شوند مربوط است.
- stage کردن باینری‌های همراه با ساخت AWG AAR دو کار جداست. AARِ gomobile وصله‌شده را در `V2rayNG/app/libs/libv2ray.aar` قرار دهید. در تغییر gitlink، pin Xray، وصله، ABI یا API، کلید cache را تازه کنید.
- `libgojni.so`، `libhev-socks5-tunnel.so`، `libhevsockstun.so`، `libaether.so`، `libpsiphon-tunnel-core.so` و `liblyrebird.so` در APK لازم‌اند. هر ELF را از نظر کلاس و machine بررسی کنید. ARMv7 به ELF32/ARM و ARM64 به ELF64/AArch64 نیاز دارد. CI شاخهٔ ARMv7 شناسهٔ API چهار باینریِ ساخته‌شده را نیز از ELF note کنترل می‌کند.
- حضور سه فایل Geo، نام ماژول `amneziawg-go/v3` و نماد `reloadGeodataIfChanged` در `libgojni.so`، package، versionCode، versionName، minSdk، ABI و R8 از روی آرتیفکت واقعی بررسی شوند. حضور نماد و فایل، جایگزین آزمون اتصال روی اندروید نیست.

## ۷. نتیجهٔ آزمون و کنترل رگرسیون

| معماری | flavor | آزمون واحد JVM | خطای lint | هشدار lint |
|---|---|---:|---:|---:|
| `arm64-v8a` | `playstore` | 1,133 موفق | 0 | 129 |
| `arm64-v8a` | `fdroid` | 1,133 موفق | 0 | 127 |
| `armeabi-v7a` | `playstore` | 1,133 موفق | 0 | 127 |
| `armeabi-v7a` | `fdroid` | 1,133 موفق | 0 | 127 |

۱۵ آزمون مستقلِ تصمیم‌های شروع و توقف، بی‌اعتبارسازی شروع مجدد و رقابت با تغییر شبکه نیز موفق شدند. APKهای Debug هر دو flavor برای هر معماری ساخته شدند. در شاخهٔ ARMv7، بررسی بسته‌بندی نسخهٔ F-Droid با همان HEAD و فیلتر صریح `armeabi-v7a` انجام شد.

**Not run** برای هر دو معماری، اتصال و قطع VPN روی گوشی یا شبیه‌ساز، توقف تکراری یا هم‌زمان با راه‌اندازی، Stop ویجت و اعلان هنگام قطع‌ووصلی اینترنت، حذف از Recent Apps، و سناریوهای عملی proxy-only، Root، Hotspot و AWG اجرا نشدند. هیچ دستگاه یا شبیه‌سازی در دسترس نبود. فرایند مهاجرت داده از P80.1 به APKهای امضاشدهٔ این دوره نیز روی دستگاه آزمون نشده است.

### آزمون‌های هدفمند

- **داده و اشتراک** `SubscriptionProfilesTest`، `SubscriptionMutationTest`، `SubscriptionImportNamesTest`، `MainViewModelServersChangedTest`، `ProfileBatchRenamerTest`، `RetiredBackupMigrationTest`.
- **شبکه، شمارنده و lifecycle** `WireguardFmtTest`، `PolicyGroupGeoIpTest`، `ProfileTrafficTest`، `ProfileTrafficCounterTest`، `ServiceToggleTest`، `ServiceLifecycleGateTest`، `AwgWakeRecoveryTest`، `RootRuntimeGuardTest`.
- **رابط و آماده‌سازی Geo** `MainImportMenuTest`، `MainSubscriptionInfoTest`، `LogcatEntryTest`، `PerAppListTest`، `AppManagerUtilTest`، `BundledGeoFilesTest`.
- آزمون رگرسیون P80 در زیرماژول با نام `TestACoreStartedAfterTheGeodataFilesChangedMatchesByTheNewOnes`. اسکریپت پس از کنار هم گذاشتن wrapper و Xray وصله‌شده `go test ./... -count=1` را اجرا می‌کند.
- امضای v2/v3 و alignment هر APK از خود فایل بررسی شدند. فرمول versionCode از Manifest به‌دست آمد و به اسم فایل اتکا نشد.


`ServiceLifecycleGateTest`، `ReloadOutcomeTest` و `ServiceToggleTest` را پیش از مجموعهٔ کامل اجرا کنید. برای سناریوهای روی دستگاه، شروع سرد، دو شروع پشت سر هم، لغو هنگام آماده‌سازی، چند توقف، توقف حین تغییر Wi-Fi و دیتای موبایل، بیداری AWG، بسته‌شدن وظیفهٔ اصلی و خاتمهٔ میانبر شفاف را جداگانه ثبت کنید. بعد از هر توقف، قطع تونل، حذف اعلان، عدم بازاتصال ناخواسته، آزاد شدن Hotspot، پاک‌سازی قواعد Root و حفظ آمار مصرف را بررسی کنید. برای ارتقا، ورود اشتراک، GUID، مصرف، نگاشت گروه‌ها، چندبار تعویض سربرگ، مرتب‌سازی نتایج و Backup & Restore را با دادهٔ نسخهٔ قبل کنترل کنید.

## ۸. خروجی‌های امضاشدهٔ P81.1

| معماری | اندازه (بایت) | SHA-256 فایل | دانلود |
|---|---:|---|---|
| ARM64 / Android 10 و بالاتر | 49,333,902 | `6b1cb0e7c220d85ec5d57d0001f384194f334748b453a9d50d3520e442a5ad7e` | [v2ray_2.4.5-P81.1_arm64-v8a.apk](https://github.com/mtpali/PattNG/releases/download/v2ray-2.4.5-P81.1/v2ray_2.4.5-P81.1_arm64-v8a.apk) |
| ARMv7 / Android 9 و بالاتر | 49,964,706 | `738713cc5260ac7cf0c89dd532f5a8be14a244378019692aa8ce48eb667c878e` | [v2ray_2.4.5-P81.1-android9_armeabi-v7a.apk](https://github.com/mtpali/PattNG/releases/download/v2ray-2.4.5-P81.1/v2ray_2.4.5-P81.1-android9_armeabi-v7a.apk) |

هویت بسته، نسخه، حداقل API، معماری، شش کتابخانهٔ بومی، سه فایل Geo و حضور AWG و بازخوانی Geo در هسته از خود APK تأیید شد. هر دو خروجی با R8 ساخته شدند. هویت و محتوای همهٔ ورودی‌های APK پس از امضا با خروجی Release اولیه برابر بود. هم‌ترازی ۱۶ کیلوبایتی با `zipalign -c -P 16 4` موفق بود.

## ۹. گواهی عمومی و امضای نسخه‌های آینده

کلید مشترک P81.1 از نوع RSA 3072 در قالب PKCS12 با alias برابر `v2ray-p81-release` است. گواهی زیر از پشتیبان استخراج شده و در هر دو APK وجود دارد. اعتبار گواهی تا ۲۹ آوریل ۲۰۵۴ است. امضاهای v2 و v3 هر دو فایل تأیید شدند.

**SHA-256 گواهی** `fd37946cc398168c892087b2684230349ca2673c68ede710f6144e1ba6df6152`

```pem
-----BEGIN CERTIFICATE-----
MIID3jCCAkagAwIBAgIJAO9R6+5MQZRbMA0GCSqGSIb3DQEBCwUAMBwxGjAYBgNV
BAMTEXYycmF5IFA4MSBSZWxlYXNlMCAXDTI2MTIxMjA3MjYwM1oYDzIwNTQwNDI5
MDcyNjAzWjAcMRowGAYDVQQDExF2MnJheSBQODEgUmVsZWFzZTCCAaIwDQYJKoZI
hvcNAQEBBQADggGPADCCAYoCggGBAKsiZqLzbENQM0ijcL17cMY+ZzNQCby2hxCc
ifCIm+OjUVaDmHAKfzCRIN4NFRGCbkHJQtwF8O52uvZkEgy1rmRKUF858twVCmii
8EQIKgjuw+kedEC4Dr3r5uYpaxbzSfZQ+rdBbCZyr+llhBeeUXpEJgWLnrMIlbot
n06CKJvSY2AxcPmAmcHDT1HZm9SM40MkCCHX5N7/zY7p8gtn6W8Mlg3dgKIP70/L
bpGqnKZIkCUh3pcOpei95odY/+PeCEq5v2070rMHXpnpYGVWUosO7z4nT7DkX0NI
+RP/cBXU5j7wLP5yS8sh/+rzrw3XrEAnXc3D+9LSEEeLDQe8M5a+9AJSwp69dqcB
RseLuLAZK1vy8T2I/2pvJT0MplPqjWuni1cOdcMWS6TUI6Mro6Oowlt11DWqdacG
+1AKWdNyMDhm7zEhxSWHs0c81UXOaHtC0VE+w/u+mNIZD0FfGZeKIwjMOwRby3Z7
TF//p4NTu6V4ERuBiBWwX+XjNM8cPwIDAQABoyEwHzAdBgNVHQ4EFgQUzFMs1x8d
xBiBtsP1e2ztTVv1IugwDQYJKoZIhvcNAQELBQADggGBAEALtPk7lu3IvFCtcb/Q
4CqqvnuAPc4M1BJVdPspvoEAuwH5JEsS7QNLSU0uRExO8TV6XfIifQIJK07zvi2A
90cBh7nxZrmjtnKPUBmhTsj5BaIq2Kvaf9+clVlPCLwb0EDm3gkfkhXc4YGj4YdS
sI/RbjYHMn+DH0lgOHe/cMRpSgJukBHBr5VlDwl0WSaMEiw8cBFRWts0ft4q2sIc
qnfeh7sLev71F+gt+NNuQZWrYNdn3gm9kkoegv4b73s6YNn+TeQkOnieDdc/onEJ
hZX8iXNz7uH5WQScPRT3KCYmnP8BrZ0buvuD3Orcnf5mIUBp8jaZn/DOFSIJKxqk
EvmD0v8tnmDQOVg976LsbS2E2t5H3K3TS5hemdnFy0bM6EMyNFO/MO1D/73FBXst
G67dJmeugKpSpHj04sRoEFG/nRNKMHTgHxdmrHsM3aDjciSERHomHgY5bGJl+znu
XagFLQS05SGOQns2HXYm2iCuk9VT60AWV8g5DZFla8dkSA==
-----END CERTIFICATE-----
```

گواهی عمومی برای تشخیص امضای صحیح است. برای امضای جدید، مالک از پشتیبان خصوصی `v2ray_P81_PRIVATE_signing_backup.zip` شامل `v2ray-p81-release.p12`، `signing.json` و اثرانگشت استفاده می‌کند. ابتدا اثرانگشت را با مقدار بالا تطبیق دهید. عملیات امضا را در محیط خصوصی انجام دهید. فایل‌ها و رمزها را از Git، ضمیمهٔ عمومی، گزارش و لاگ‌ها خارج نگه دارید.

در محیط خصوصی، مسیرهای ورودی و خروجی را در متغیرهای زیر و رمز را در متغیر محیطی `PATTNG_RELEASE_SIGNING_PASS` قرار دهید. خروجی نهایی را با گواهی بالا، شناسهٔ برنامه، ABI، minSdk و versionCode کنترل کنید.

```bash
zipalign -P 16 -f 4 "$PATTNG_UNSIGNED_APK" "$PATTNG_ALIGNED_APK"
apksigner sign --ks "$PATTNG_KEYSTORE" --ks-type PKCS12 \
  --ks-key-alias v2ray-p80-release \
  --ks-pass env:PATTNG_RELEASE_SIGNING_PASS \
  --key-pass env:PATTNG_RELEASE_SIGNING_PASS \
  --v1-signing-enabled false --v2-signing-enabled true \
  --v3-signing-enabled true --v4-signing-enabled false \
  --out "$PATTNG_SIGNED_APK" "$PATTNG_ALIGNED_APK"
apksigner verify --verbose --print-certs --min-sdk-version 24 --max-sdk-version 37 "$PATTNG_SIGNED_APK"
zipalign -c -P 16 4 "$PATTNG_SIGNED_APK"
aapt2 dump badging "$PATTNG_SIGNED_APK"
sha256sum "$PATTNG_SIGNED_APK"
```



پیش از مهاجرت از P80.1 به P81.1 با کلید جدید، از **Backup & Restore** خروجی بگیرید و آن را خارج از فضای اختصاصی برنامه نگه دارید. سپس نسخهٔ قبلی را حذف کنید، APK سازگار را نصب کنید و پشتیبان را بازیابی کنید. از P81.1 به بعد، برای ارتقای مستقیم شناسهٔ بسته، گواهی P81 و افزایش کد واقعی را رعایت کنید.

## ۱۰. مبنای ماشین‌خوان

```json
{
  "report_date_tehran": "2026-12-12",
  "repository": "https://github.com/mtpali/PattNG",
  "upstream_tag": "2.4.5-P81",
  "upstream_commit": "a9833ac19c63eecad94b9bac9ae2d95451f802e4",
  "application_id": "com.v2ray.ang",
  "display_name": "v2ray",
  "version_code_base": 770,
  "playstore_apk_version_code": 4000770,
  "android_lib_xray_lite": "a274c105d2cdd0155780754c7242b5072a2aaf46",
  "aether": "d58f9d568083129ce2c767c85054021eb3ee6a38",
  "hev_socks5_tunnel": "74a76b9eca60f34b72f333f8664d353a0c9adf20",
  "signer_alias": "v2ray-p81-release",
  "signer_certificate_sha256": "fd37946cc398168c892087b2684230349ca2673c68ede710f6144e1ba6df6152",
  "signer_backup": "v2ray_P81_PRIVATE_signing_backup.zip",
  "device_runtime": "Not run",
  "builds": [
    {
      "abi": "arm64-v8a",
      "branch": "feature/v2ray-p81",
      "head": "68af028ba7a556a6c41fe860a250bc76fbc37fd7",
      "tree": "fb3d8f4d9f508bcd7a75aaea1a84f2dbb8ff5e21",
      "min_sdk": 29,
      "version_name": "2.4.5-P81.1",
      "validation": {
        "playstore": {
          "unit_tests": 1133,
          "lint_errors": 0,
          "lint_warnings": 129
        },
        "fdroid": {
          "unit_tests": 1133,
          "lint_errors": 0,
          "lint_warnings": 127
        }
      },
      "signed_apk_sha256": "6b1cb0e7c220d85ec5d57d0001f384194f334748b453a9d50d3520e442a5ad7e",
      "apk_url": "https://github.com/mtpali/PattNG/releases/download/v2ray-2.4.5-P81.1/v2ray_2.4.5-P81.1_arm64-v8a.apk",
      "upstream_apk_sha256": "636dca17b549a37ed62e65a3c2f65ee7587d4f020423b092e970d928eb0e4fb7",
      "custom_files_vs_p81": 192
    },
    {
      "abi": "armeabi-v7a",
      "branch": "feature/v2ray-p81-armv7-android9",
      "head": "5b59fb748647a75eabf1e2426676e2c4905d5dfb",
      "tree": "2f10076f682f488aa6d60d8cbb0d75ca7a58e13d",
      "min_sdk": 28,
      "version_name": "2.4.5-P81.1-android9",
      "validation": {
        "playstore": {
          "unit_tests": 1133,
          "lint_errors": 0,
          "lint_warnings": 127
        },
        "fdroid": {
          "unit_tests": 1133,
          "lint_errors": 0,
          "lint_warnings": 127
        }
      },
      "signed_apk_sha256": "738713cc5260ac7cf0c89dd532f5a8be14a244378019692aa8ce48eb667c878e",
      "apk_url": "https://github.com/mtpali/PattNG/releases/download/v2ray-2.4.5-P81.1/v2ray_2.4.5-P81.1-android9_armeabi-v7a.apk",
      "upstream_apk_sha256": "54ae188139c6e99e653e5a452fef3d98bf39fb3442523096bba6956d3e7263e3",
      "custom_files_vs_p81": 193
    }
  ],
  "source_url": "https://raw.githubusercontent.com/mtpali/PattNG/ff83ecc653716a471f27d2b8d89a7fc883659fd8/PattNG-P81.1.bundle",
  "source_sha256": "cb2c6be7caf366c5349cf04d19ad1d979a118400831e24b468ad27697825c0a2",
  "updated_tehran": "2026-12-13",
  "signing_schemes": [
    "v2",
    "v3"
  ],
  "signing_key_type": "PKCS12 / RSA 3072"
}
```

## ۱۱. پیوست اختلاف‌ها و تحویل بعدی

### تفاوت دو معماری

خروجی `git diff --name-status feature/v2ray-p81 feature/v2ray-p81-armv7-android9` شامل ۹ مسیر است.

```text
M	.github/workflows/build.yml
M	README.md
M	V2rayNG/app/build.gradle.kts
M	V2rayNG/app/src/main/java/com/v2ray/ang/core/CoreServiceManager.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/CoreVpnService.kt
M	compile-aether.sh
M	compile-hevtun.sh
M	scripts/build-amnezia-libv2ray.sh
M	scripts/prepare_native.py
```

### تغییرات سفارشی نسبت به تگ مرجع

ARM64 در ۱۹۲ مسیر و ARMv7 در ۱۹۳ مسیر با تگ P81 تفاوت دارد. فهرست زیر برای ARM64 است. برای جزئیات هر مسیر `git diff 2.4.5-P81 HEAD -- PATH` را در شاخهٔ مربوط اجرا کنید.

```text
A	.gitattributes
M	.github/workflows/build.yml
D	.github/workflows/test.yml
M	.gitignore
M	README.md
M	V2rayNG/app/build.gradle.kts
M	V2rayNG/app/proguard-rules.pro
D	V2rayNG/app/src/fdroid/res/values/strings.xml
D	V2rayNG/app/src/fdroid/res/xml/shortcuts.xml
M	V2rayNG/app/src/main/AndroidManifest.xml
D	V2rayNG/app/src/main/ic_launcher-web.png
M	V2rayNG/app/src/main/java/com/v2ray/ang/AngApplication.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/AppConfig.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/contracts/ServiceControl.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/core/AetherDelayTester.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/core/CoreConfigManager.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/core/CoreOutboundBuilder.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/core/CoreServiceManager.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/core/LauncherManager.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/core/ProfileTrafficCounter.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/core/ReloadOutcome.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/core/ServiceToggle.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/dto/GroupMapItem.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/dto/TestServiceMessage.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/dto/V2rayConfig.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/dto/entities/ProfileItem.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/dto/entities/ProfileTraffic.kt
D	V2rayNG/app/src/main/java/com/v2ray/ang/dto/entities/WebDavConfig.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/extension/_Ext.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/fmt/WireguardFmt.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/handler/AngConfigManager.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/handler/AppLocaleManager.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/handler/MmkvManager.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/handler/NotificationManager.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/handler/ProfileBatchRenamer.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/handler/SettingsManager.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/handler/SubscriptionMutation.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/handler/SubscriptionProfiles.kt
D	V2rayNG/app/src/main/java/com/v2ray/ang/handler/WebDavManager.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/helper/MessageHelper.kt
D	V2rayNG/app/src/main/java/com/v2ray/ang/receiver/BootReceiver.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/receiver/ServiceStopReceiver.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/receiver/WidgetProvider.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/root/HotspotSession.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/root/RootLanSharing.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/root/RootProxyManager.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/root/RootRuntimeGuard.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/service/AwgWakeRecovery.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/CoreProxyOnlyService.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/CoreRootService.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/CoreTestService.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/CoreVpnService.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/NetworkMonitor.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/QSTileService.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/service/RealPingWorkerService.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/service/ServiceLifecycle.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/BackupActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/LogcatActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/SettingsActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/SubSettingActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/UserAssetActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/base/EditorOutcomeEffect.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/compose/SubscriptionUpdateDialog.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/compose/Theme.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/MainActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/MainContract.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainBottomBar.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainCustomization.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainDialogs.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainDrawer.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainGroupTab.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainImportMenu.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainScreen.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainServerPager.kt
A	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainSubscriptionInfo.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/main/component/MainTopBar.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/mobile/server/ServerUiState.kt
D	V2rayNG/app/src/main/java/com/v2ray/ang/ui/shortcut/ScScannerActivity.kt
D	V2rayNG/app/src/main/java/com/v2ray/ang/ui/shortcut/ScStartActivity.kt
D	V2rayNG/app/src/main/java/com/v2ray/ang/ui/shortcut/ScStopActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/shortcut/ScSwitchActivity.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/tv/main/TvGroupTab.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/tv/main/TvMainDrawer.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/tv/main/TvMainScreen.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/tv/main/TvMainTopBar.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/ui/tv/settings/TvSettingsForm.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/util/AppManagerUtil.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/vm/BackupViewModel.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/vm/LogcatViewModel.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/vm/MainDataSource.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/vm/MainRepository.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/vm/MainViewModel.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/vm/PerAppProxyViewModel.kt
M	V2rayNG/app/src/main/java/com/v2ray/ang/vm/UserAssetViewModel.kt
D	V2rayNG/app/src/main/res/drawable-mdpi/ic_stat_name_black.png
D	V2rayNG/app/src/main/res/drawable-night/ic_action_done.xml
D	V2rayNG/app/src/main/res/drawable-night/ic_description_24dp.xml
D	V2rayNG/app/src/main/res/drawable-night/ic_outline_filter_alt_24.xml
D	V2rayNG/app/src/main/res/drawable-night/ic_save_24dp.xml
D	V2rayNG/app/src/main/res/drawable-night/ic_select_all_24dp.xml
D	V2rayNG/app/src/main/res/drawable-night/nav_header_bg.png
D	V2rayNG/app/src/main/res/drawable-nodpi/ic_pattng_logo.png
D	V2rayNG/app/src/main/res/drawable-xhdpi/ic_stat_name_black.png
D	V2rayNG/app/src/main/res/drawable-xxhdpi/ic_stat_name_black.png
D	V2rayNG/app/src/main/res/drawable-xxxhdpi/ic_stat_name_black.png
D	V2rayNG/app/src/main/res/drawable/ic_action_done.xml
D	V2rayNG/app/src/main/res/drawable/ic_description_24dp.xml
D	V2rayNG/app/src/main/res/drawable/ic_donate_24dp.xml
A	V2rayNG/app/src/main/res/drawable/ic_launcher_foreground.xml
A	V2rayNG/app/src/main/res/drawable/ic_locate_selected.xml
D	V2rayNG/app/src/main/res/drawable/ic_outline_filter_alt_24.xml
D	V2rayNG/app/src/main/res/drawable/ic_qu_scan_24dp.xml
D	V2rayNG/app/src/main/res/drawable/ic_qu_start_24dp.xml
D	V2rayNG/app/src/main/res/drawable/ic_qu_stop_24dp.xml
D	V2rayNG/app/src/main/res/drawable/ic_qu_switch_24dp.xml
D	V2rayNG/app/src/main/res/drawable/ic_rounded_corner_active.xml
D	V2rayNG/app/src/main/res/drawable/ic_rounded_corner_inactive.xml
D	V2rayNG/app/src/main/res/drawable/ic_save_24dp.xml
D	V2rayNG/app/src/main/res/drawable/ic_select_all_24dp.xml
A	V2rayNG/app/src/main/res/drawable/ic_widget_transparent.xml
D	V2rayNG/app/src/main/res/drawable/nav_header_bg.png
M	V2rayNG/app/src/main/res/layout/widget_switch.xml
M	V2rayNG/app/src/main/res/mipmap-anydpi/ic_launcher.xml
M	V2rayNG/app/src/main/res/mipmap-anydpi/ic_launcher_round.xml
M	V2rayNG/app/src/main/res/mipmap-hdpi/ic_launcher.png
D	V2rayNG/app/src/main/res/mipmap-hdpi/ic_launcher_bg.png
D	V2rayNG/app/src/main/res/mipmap-hdpi/ic_launcher_foreground.png
M	V2rayNG/app/src/main/res/mipmap-hdpi/ic_launcher_round.png
M	V2rayNG/app/src/main/res/mipmap-mdpi/ic_launcher.png
D	V2rayNG/app/src/main/res/mipmap-mdpi/ic_launcher_bg.png
D	V2rayNG/app/src/main/res/mipmap-mdpi/ic_launcher_foreground.png
M	V2rayNG/app/src/main/res/mipmap-mdpi/ic_launcher_round.png
M	V2rayNG/app/src/main/res/mipmap-xhdpi/ic_launcher.png
D	V2rayNG/app/src/main/res/mipmap-xhdpi/ic_launcher_bg.png
D	V2rayNG/app/src/main/res/mipmap-xhdpi/ic_launcher_foreground.png
M	V2rayNG/app/src/main/res/mipmap-xhdpi/ic_launcher_round.png
M	V2rayNG/app/src/main/res/mipmap-xxhdpi/ic_launcher.png
D	V2rayNG/app/src/main/res/mipmap-xxhdpi/ic_launcher_bg.png
D	V2rayNG/app/src/main/res/mipmap-xxhdpi/ic_launcher_foreground.png
M	V2rayNG/app/src/main/res/mipmap-xxhdpi/ic_launcher_round.png
M	V2rayNG/app/src/main/res/mipmap-xxxhdpi/ic_launcher.png
D	V2rayNG/app/src/main/res/mipmap-xxxhdpi/ic_launcher_bg.png
D	V2rayNG/app/src/main/res/mipmap-xxxhdpi/ic_launcher_foreground.png
M	V2rayNG/app/src/main/res/mipmap-xxxhdpi/ic_launcher_round.png
D	V2rayNG/app/src/main/res/values-ar/strings.xml
D	V2rayNG/app/src/main/res/values-az/strings.xml
D	V2rayNG/app/src/main/res/values-bn/strings.xml
D	V2rayNG/app/src/main/res/values-bqi-rIR/strings.xml
D	V2rayNG/app/src/main/res/values-fa/strings.xml
D	V2rayNG/app/src/main/res/values-pt-rBR/strings.xml
D	V2rayNG/app/src/main/res/values-ru/strings.xml
D	V2rayNG/app/src/main/res/values-vi/strings.xml
D	V2rayNG/app/src/main/res/values-zh-rCN/strings.xml
D	V2rayNG/app/src/main/res/values-zh-rTW/strings.xml
M	V2rayNG/app/src/main/res/values/arrays.xml
M	V2rayNG/app/src/main/res/values/ic_launcher_background.xml
M	V2rayNG/app/src/main/res/values/strings.xml
M	V2rayNG/app/src/main/res/xml/shortcuts.xml
M	V2rayNG/app/src/test/java/com/v2ray/ang/core/AetherDelayTesterTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/core/AmneziaDnsTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/core/PolicyGroupGeoIpTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/core/ProfileTrafficCounterTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/core/ProfileTrafficTest.kt
M	V2rayNG/app/src/test/java/com/v2ray/ang/core/ReloadOutcomeTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/core/ServiceToggleTest.kt
M	V2rayNG/app/src/test/java/com/v2ray/ang/fmt/WireguardFmtTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/handler/BundledGeoFilesTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/handler/ProfileBatchRenamerTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/handler/RetiredBackupMigrationTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/handler/SubscriptionImportNamesTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/handler/SubscriptionMutationTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/handler/SubscriptionProfilesTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/service/AwgWakeRecoveryTest.kt
D	V2rayNG/app/src/test/java/com/v2ray/ang/service/CoreRootServiceTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/service/RootRuntimeGuardTest.kt
D	V2rayNG/app/src/test/java/com/v2ray/ang/service/RootServiceLateSetupTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/service/ServiceLifecycleGateTest.kt
M	V2rayNG/app/src/test/java/com/v2ray/ang/ui/main/MainImportMenuTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/ui/main/MainSubscriptionInfoTest.kt
M	V2rayNG/app/src/test/java/com/v2ray/ang/ui/main/MainViewModelServersChangedTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/ui/perappproxy/PerAppListTest.kt
M	V2rayNG/app/src/test/java/com/v2ray/ang/ui/tv/main/TvMainInteractionTest.kt
A	V2rayNG/app/src/test/java/com/v2ray/ang/util/AppManagerUtilTest.kt
A	V2rayNG/app/src/test/resources/policy-group-p69.json
A	branding/launcher-source.png
M	compile-hevtun.sh
A	core/patches/amneziawg-go-s4.patch
A	core/patches/xray-core-amneziawg.patch
M	fastlane/metadata/android/en-US/images/icon.png
A	scripts/build-amnezia-libv2ray.sh
A	scripts/generate_launcher_icons.py
A	scripts/prepare_native.py
```

### خروجی مورد انتظار از ارتقای بعدی

دو شاخه با کامیت‌های مستقل، بستهٔ Git با تاریخچهٔ کامل، APK امضاشدهٔ هر معماری در صورت دسترسی به کلید، گزارش تست و lint، SHA-256 فایل‌ها و گواهی، محدودیت‌ها و نتیجهٔ آزمون دستگاه را تحویل دهید. لینک‌ها و JSON را با نتایج واقعی نسخهٔ تازه به‌روز کنید. با کلون تازه از فایل تحویلی، وجود هر دو HEAD را بررسی کنید. انتشار در مخزن عمومی به درخواست مالک انجام شود.
