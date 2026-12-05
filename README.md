# PattNG

This build is maintained in [mtpali/PattNG](https://github.com/mtpali/PattNG), based on
upstream [2.4.5-P79](https://github.com/patterniha/PattNG/tree/2.4.5-P79)
(`1c24df0e73e8199e864314c90a008c258ce2a830`). Upstream licenses and credits are preserved below.

- Application ID: `com.v2ray.ang`.
- Release: `2.4.5-P79.1-android9` (`versionCode` `4000768` in the Play Store flavor). The release build targets `armeabi-v7a` and requires Android 9 (API 28).
- R8 code optimization and resource shrinking are enabled, with Gson/JNI compatibility rules.
- Policy-group exports use standard GeoIP references. Imported P69 CN/private aliases are
  normalized without changing servers, selectors, fallback tags, DNS settings or custom databases.
- The supplied launcher mark is centered inside the Android adaptive-icon safe zone and also
  provided as legacy, round and monochrome icons.

### Build

Use JDK 21, the checked-in Gradle wrapper, Android platform 37.1, build-tools 37.0.0,
NDK 30.0.16248370, Go 1.27 and `protoc`. Initialize submodules recursively.
Install the `gomobile` and `gobind` versions declared by `AndroidLibXrayLite/go.mod`.
From the repository root, with `ANDROID_HOME` set:

```sh
export ANDROID_NDK_HOME="$ANDROID_HOME/ndk/30.0.16248370"
export NDK_HOME="$ANDROID_NDK_HOME"
export ABI_FILTERS=armeabi-v7a
python3 scripts/prepare_native.py
bash scripts/build-amnezia-libv2ray.sh V2rayNG/app/libs/libv2ray.aar
GNUMAKE=make bash compile-hevtun.sh
cp -r libs/. V2rayNG/app/libs/
rustup target add armv7-linux-androideabi
bash compile-aether.sh
cp -r libs-aether/. V2rayNG/app/libs/
cd V2rayNG
./gradlew :app:testPlaystoreDebugUnitTest :app:compilePlaystoreDebugKotlin \
  :app:assemblePlaystoreDebug :app:assemblePlaystoreRelease -PABI_FILTERS=armeabi-v7a
```

The Actions workflow also checks the F-Droid debug build and uploads an unsigned
ARMv7 release APK. Sign it with the key designated for the Android 9 build.
The native setup verifies the P79 APK checksum and submodule revisions and stages the Geo databases used by the bundled routing presets. The Xray build
uses the revision declared by the wrapper and applies the AmneziaWG patches before generating the AAR.

v2rayNG fork for Iranians

**تغییرات v2rayNG:**

* اضافه شدن cipherSuites و فینگرپرینت unsafe در تنظیمات و شیرلینک.

* اضافه شدن هسته‌ی aether

**تغییرات Xray-core:**

* امکان اتصال به کانفیگ‌های غیر رمزنگاری شده برای آدرس‌های عمومی در VLESS و TROJAN

## حمایت

اگر کارهای بنده باعث دسترسی شما به اینترنت آزاد شده است ممنون میشم حمایتی هم از اینجانب انجام دهید

`USDT (BEP20)`: 0x76a768B53Ca77B43086946315f0BDF21156bF424

`USDT (TRC20)`: TU5gKvKqcXPn8itp1DouBCwcqGHMemBm8o

`TON (TON)`: UQAc-mZB3y7uxWHKiMmq0ORZEYgycWDWZ4V1k73HsXvTJx-i

@patterniha
