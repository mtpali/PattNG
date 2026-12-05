"""Stage native inputs and routing databases from the exact upstream P79 release.

No downloaded executable is run here. The APK is used as a ZIP containing the
Aether, Psiphon and transport binaries, and the Geo files used by the bundled
routing presets. Build the AmneziaWG AAR separately.
HEV can subsequently be rebuilt from the pinned submodule with compile-hevtun.sh.
"""

from pathlib import Path
import hashlib
import os
import subprocess
import tempfile
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NATIVE = ROOT / 'V2rayNG/app/libs'
ASSETS = ROOT / 'V2rayNG/app/src/main/assets'
INPUTS = {
    'pattng-p79-armv7.apk': (
        'https://github.com/patterniha/PattNG/releases/download/2.4.5-P79/PattNG_2.4.5-P79_armeabi-v7a.apk',
        '4e337f7611e7b91a27e7f70edd6fe8f647a328444ded029185fd69a0254685b0',
    ),
}
REVISIONS = {
    'AndroidLibXrayLite': '21404f2ab5732072b6fde1607366e82a050dadf4',
    'aether': 'd58f9d568083129ce2c767c85054021eb3ee6a38',
    'hev-socks5-tunnel': '75dbc1e9ace6c70d3d1b94df7c283efe1de7effc',
}
for name, expected in REVISIONS.items():
    actual = subprocess.check_output(['git', 'rev-parse', f'HEAD:{name}'], cwd=ROOT, text=True).strip()
    if actual != expected:
        raise SystemExit(f'{name} revision changed; update the verified native inputs before building.')

cache = Path(os.environ.get('PATTNG_NATIVE_CACHE', str(Path(tempfile.gettempdir()) / 'pattng-native-p79-armv7')))
cache.mkdir(parents=True, exist_ok=True)
for name, (url, digest) in INPUTS.items():
    path = cache / name
    if not path.exists():
        temporary = path.with_suffix(path.suffix + '.download')
        urllib.request.urlretrieve(url, temporary)
        temporary.replace(path)
    if hashlib.file_digest(path.open('rb'), 'sha256').hexdigest() != digest:
        raise SystemExit(f'SHA-256 verification failed: {name}')
NATIVE.mkdir(parents=True, exist_ok=True)
libraries = ('libaether.so', 'libpsiphon-tunnel-core.so', 'liblyrebird.so', 'libhev-socks5-tunnel.so', 'libhevsockstun.so')
with zipfile.ZipFile(cache / 'pattng-p79-armv7.apk') as apk:
    for name in libraries:
        target = NATIVE / 'armeabi-v7a' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(apk.read(f'lib/armeabi-v7a/{name}'))
    for name in ('geoip.dat', 'geosite.dat', 'geoip-only-cn-private.dat', 'psiphon_servers.dat', 'psiphon_servers.stamp'):
        (ASSETS / name).write_bytes(apk.read(f'assets/{name}'))
print('Verified and staged the pinned ARMv7 native inputs and routing databases.')
