"""Stage native inputs and routing databases from the exact upstream P80 release.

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
    'pattng-p80-arm64.apk': (
        'https://github.com/patterniha/PattNG/releases/download/2.4.5-P80/PattNG_2.4.5-P80_arm64-v8a.apk',
        '292e1d44c85542b1e1dba797d9474841ee140f880dc91b2ef21fa1200908aa98',
    ),
}
REVISIONS = {
    'AndroidLibXrayLite': 'a746c541507207d83c06f1b3215fba017bb52e7e',
    'aether': 'd58f9d568083129ce2c767c85054021eb3ee6a38',
    'hev-socks5-tunnel': '75dbc1e9ace6c70d3d1b94df7c283efe1de7effc',
}
for name, expected in REVISIONS.items():
    actual = subprocess.check_output(['git', 'rev-parse', f'HEAD:{name}'], cwd=ROOT, text=True).strip()
    if actual != expected:
        raise SystemExit(f'{name} revision changed; update the verified native inputs before building.')

cache = Path(os.environ.get('PATTNG_NATIVE_CACHE', str(Path(tempfile.gettempdir()) / 'pattng-native-p80')))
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
with zipfile.ZipFile(cache / 'pattng-p80-arm64.apk') as apk:
    for name in libraries:
        target = NATIVE / 'arm64-v8a' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(apk.read(f'lib/arm64-v8a/{name}'))
    for name in ('geoip.dat', 'geosite.dat', 'geoip-only-cn-private.dat', 'psiphon_servers.dat', 'psiphon_servers.stamp'):
        (ASSETS / name).write_bytes(apk.read(f'assets/{name}'))
print('Verified and staged the pinned arm64 native inputs and routing databases.')
