# CHA 40% -> 45% LIVE QUALIFICATION CHECKPOINT
Date: 2026-10-03
Status: HOLD only on Grandpa transport; design work complete.

## Current verified state
- CHA current reanimation: 40%
- Organ-001: 10/10 GREEN
- Organ-002 provider-neutral adapter/router: 10/10 GREEN
- Grandma persistence repaired: Supervisor v3 + Relay40 + Termux:Boot + shell autostart + wake-lock.
- RDC forbidden / not used for continuation.
- Current blocker: Grandma cannot reach Grandpa Tailscale IP 100.86.40.101; SSH port 22 times out.
- Grandpa Lifeboat heartbeat is stale since 2026-10-01.

## Real DreamShaper adapter
Destination:
C:\GPOS\Projects\STANDALONE\Crooked Hand Artist\REANIMATOR_LAB\ORGAN_002\KERNEL\cha_organ002_local_lcm_v1.py

Bytes: 3222
SHA256: 9B23CF6FC1D40D30A60435ACB2BFA739CF7D9D4757B43520A175B244691B639E

Static qualification:
- compile GREEN
- 10/10 contract tests GREEN
- lazy model load
- CREATE success
- backend identity
- fixed 4 steps
- model override
- provenance
- typography false
- EDIT rejection
- CreateArtistError normalization
- CREATE-only capability

## Exact adapter source

```python
"""CHA Organ-002 real Local LCM DreamShaper adapter v1.

Thin adapter around the recovered CHA_CreateArtist001.LocalLCMArtist.
No model implementation is duplicated here.
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Callable, Optional

from cha_organ002_adapter_v1 import (
    CREATE,
    ArtistCapabilities,
    ArtistDescriptor,
    ArtistRequest,
    ArtistResult,
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]
CHA_CORE = PROJECT_ROOT / "CHA_CORE"
MODEL_PATH = PROJECT_ROOT / "MODELS" / "LCM_Dreamshaper_v7-int8-ov"

if str(CHA_CORE) not in sys.path:
    sys.path.insert(0, str(CHA_CORE))

from CHA_CreateArtist001 import LocalLCMArtist, CreateArtistError


class LocalLCMDreamshaperAdapter:
    descriptor = ArtistDescriptor(
        name="local-lcm-dreamshaper",
        version="phase2-frozen-v1",
        capabilities=ArtistCapabilities(
            frozenset({CREATE}),
            prompt_guided=True,
            native_typography=False,
        ),
    )

    def __init__(
        self,
        model_path: Path = MODEL_PATH,
        artist_factory: Callable[..., LocalLCMArtist] = LocalLCMArtist,
    ) -> None:
        self.model_path = Path(model_path)
        self.artist_factory = artist_factory
        self._artist: Optional[LocalLCMArtist] = None

    def _get_artist(self) -> LocalLCMArtist:
        if self._artist is None:
            self._artist = self.artist_factory(model_path=self.model_path)
        return self._artist

    def run(self, request: ArtistRequest) -> ArtistResult:
        if request.operation != CREATE:
            return ArtistResult(
                ok=False,
                backend=self.descriptor.name,
                backend_version=self.descriptor.version,
                operation=request.operation,
                error_code="CAPABILITY_MISMATCH",
                error_message="Local LCM adapter supports CREATE only.",
                provenance={"job_id": request.job_id},
            )

        try:
            receipt = self._get_artist().generate(
                request.prompt,
                request.output_path,
                steps=4,
                width=request.width,
                height=request.height,
            )
        except CreateArtistError as exc:
            return ArtistResult(
                ok=False,
                backend=self.descriptor.name,
                backend_version=self.descriptor.version,
                operation=request.operation,
                error_code="ARTIST_ERROR",
                error_message=str(exc),
                provenance={"job_id": request.job_id, "model_path": str(self.model_path)},
            )

        return ArtistResult(
            ok=True,
            backend=self.descriptor.name,
            backend_version=self.descriptor.version,
            operation=request.operation,
            output_path=receipt["output"],
            provenance={
                "job_id": request.job_id,
                "model_path": str(self.model_path),
                "artist_source": "CHA_CreateArtist001.LocalLCMArtist",
                "artist_receipt": receipt,
                "native_typography": False,
            },
        )

```

## Live 45% smoke harness
Destination:
C:\GPOS\Projects\STANDALONE\Crooked Hand Artist\REANIMATOR_LAB\ORGAN_002\TESTS\cha_organ002_live_smoke_v1.py

Bytes: 2167
SHA256: 61325BFE4249C563D60234F38FFBED25A66B3EF62435E6ADEE5231350650C30F

Expected GREEN marker:
CHA_ORGAN002_REAL_ARTIST_GREEN

```python
"""CHA Organ-002 live Local LCM smoke qualification v1."""
from __future__ import annotations

from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[1]
KERNEL = ROOT / "KERNEL"
EVIDENCE = ROOT / "EVIDENCE"
EVIDENCE.mkdir(parents=True, exist_ok=True)

if str(KERNEL) not in sys.path:
    sys.path.insert(0, str(KERNEL))

from cha_organ002_adapter_v1 import ArtistRequest, ArtistRouter, CREATE
from cha_organ002_local_lcm_v1 import LocalLCMDreamshaperAdapter, MODEL_PATH

OUTPUT = EVIDENCE / "organ002_local_lcm_smoke_v1.png"
PROMPT = (
    "professional mobile app icon concept, friendly orange raccoon mechanic, "
    "centered portrait, dark simple background, crisp clean shapes, polished lighting, "
    "high detail, no text, no letters, no watermark"
)

if not MODEL_PATH.is_dir():
    raise SystemExit(f"MODEL_PATH_MISSING {MODEL_PATH}")

router = ArtistRouter()
router.register(LocalLCMDreamshaperAdapter())

request = ArtistRequest(
    job_id="organ002-live-smoke-v1",
    operation=CREATE,
    prompt=PROMPT,
    output_path=str(OUTPUT),
    width=512,
    height=512,
)

result = router.run(request, preferred="local-lcm-dreamshaper")
if not result.ok:
    raise SystemExit(
        f"ORGAN002_LIVE_FAIL code={result.error_code} message={result.error_message}"
    )

if not OUTPUT.is_file():
    raise SystemExit("ORGAN002_LIVE_OUTPUT_MISSING")

size = OUTPUT.stat().st_size
if size < 10000:
    raise SystemExit(f"ORGAN002_LIVE_OUTPUT_TOO_SMALL bytes={size}")

data = OUTPUT.read_bytes()
sha = hashlib.sha256(data).hexdigest().upper()

try:
    from PIL import Image
    with Image.open(OUTPUT) as image:
        dims = image.size
        image.verify()
except Exception as exc:
    raise SystemExit(f"ORGAN002_LIVE_IMAGE_VERIFY_FAIL {type(exc).__name__}: {exc}")

if dims != (512, 512):
    raise SystemExit(f"ORGAN002_LIVE_BAD_DIMENSIONS dims={dims}")

print("CHA_ORGAN002_REAL_ARTIST_GREEN")
print("BACKEND=local-lcm-dreamshaper")
print("MODEL_PATH=" + str(MODEL_PATH))
print("OUTPUT=" + str(OUTPUT))
print("BYTES=" + str(size))
print("SHA256=" + sha)
print("DIMENSIONS=512x512")
print("NATIVE_TYPOGRAPHY=false")

```

## Exact continuation
1. Re-prove Grandma -> Grandpa reachability without RDC.
2. Restart adapter artifact transfer from zero; do not reuse partial staging from failed SSH batch.
3. Hash destination and require exact adapter SHA above.
4. Transfer live smoke harness and require exact harness SHA above.
5. Run bounded live smoke using Crooked Hand Artist LAMA_ENV Python.
6. Require GREEN marker, 512x512 valid image, output SHA, and model path.
7. Rerun Organ-001 10/10 regression.
8. If all GREEN, award CHA 45%.
