[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Assets
**In one sentence:** The `assets` component stores repository-hosted block and worker logo images and validates them against a Sanity-URL-to-file mapping.
## Key points
- The component covers repository-hosted block and worker logo assets under `assets/block-logos/`, as stated by the validator docstring in `assets/block-logos/validate.py:1`.
- `assets/block-logos/mapping.json:1-29` maps Sanity CDN image URLs (`https://cdn.sanity.io/images/3ugk85nk/production/...`) to local PNG filenames such as `terminal.png`, `docker.png`, and `slack.png`.
- Two distinct Sanity URLs in the mapping resolve to the same local file `filesystem.png` in `assets/block-logos/mapping.json:20` and `assets/block-logos/mapping.json:28`.
- `assets/block-logos/validate.py:8-9` anchors validation with `ROOT = Path(__file__).parent` and `MAPPING = ROOT / "mapping.json"`.
- `assets/block-logos/validate.py:12-17` defines `reject_duplicate_keys(pairs: list[tuple[str, str]])` which asserts each JSON key is unique before building the mapping dict.
- `assets/block-logos/validate.py:21-24` loads the mapping with `json.loads(MAPPING.read_text(), object_pairs_hook=reject_duplicate_keys)` and asserts the mapping is non-empty.
- `assets/block-logos/validate.py:25-33` checks every mapped file exists, opens it with `PIL.Image`, and asserts `image.size == (256, 256)`, `image.format == "PNG"`, `image.mode == "RGBA"`, then calls `image.verify()`.
- `assets/block-logos/validate.py:34-37` asserts value-uniqueness via `len(mapping) == len(set(mapping))` and prints `validated {len(set(mapping.values()))} assets for {len(mapping)} Sanity URLs`.
---
## Block-logo URL mapping
Maps each hosted Sanity image URL to the checked-in local logo file consumed alongside block/worker logos (`assets/block-logos/mapping.json:1-29`):

```json
{
  "https://cdn.sanity.io/images/3ugk85nk/production/0b47a017e1b40381de770c17647c49cdf6388d1c-250x250.png": "terminal.png",
  "https://cdn.sanity.io/images/3ugk85nk/production/14a315b79990200db7341e42553e23650b34bb96-250x250.png": "docker.png",
  "https://cdn.sanity.io/images/3ugk85nk/production/2d0b896006ad463b49c28aaac14f31e00e32cfab-250x250.png": "kubernetes.png",
  "https://cdn.sanity.io/images/3ugk85nk/production/41971cfecfea5f79ff334164f06ecb34d1038dd4-250x250.png": "github.png",
  "https://cdn.sanity.io/images/3ugk85nk/production/c1965ecbf8704ee1ea20d77786de9a41ce1087d1-500x500.png": "slack.png",
  "https://cdn.sanity.io/images/3ugk85nk/production/d74b16fe84ce626345adf235a47008fea2869a60-225x225.png": "aws.png",
  "https://cdn.sanity.io/images/3ugk85nk/production/ad39089fa66d273b943394a68f003f7a19aa850e-48x48.png": "filesystem.png",
  "https://cdn.sanity.io/images/3ugk85nk/production/e86b41bc0f9c99ba9489abeee83433b43d5c9365-48x48.png": "filesystem.png"
}
```

Representative subset; full file contains 28 entries. Selected filename inventory:

| Sanity URL suffix | Local file |
|---|---|
| `0b47a017...-250x250.png` | `terminal.png` |
| `10424e31...-250x250.png` | `googlecloud.png` |
| `1350a147...-250x250.png` | `mattermost.png` |
| `54e3fa7e...-250x250.png` | `microsoft-azure.png` |
| `82bc6ed1...-250x250.png` | `email.png` |
| `c6f20e55...-48x48.png` | `secret.png` |
| `c7247cb3...-250x250.png` | `webhook.png` |
| `dfb02cfc...-596x512.png` | `redis.png` |

All keys share the `https://cdn.sanity.io/images/3ugk85nk/production/` prefix (`assets/block-logos/mapping.json:2-28`); all values are bare `.png` filenames resolved relative to `ROOT` (`assets/block-logos/validate.py:25-26`).

## Logo validation script
`assets/block-logos/validate.py:1-42` is the executable checker for the logo assets:

```python
"""Validate the repository-hosted block and worker logo assets."""

import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).parent
MAPPING = ROOT / "mapping.json"


def reject_duplicate_keys(pairs: list[tuple[str, str]]) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for key, value in pairs:
        assert key not in mapping, key
        mapping[key] = value
    return mapping


def main() -> None:
    mapping: dict[str, str] = json.loads(
        MAPPING.read_text(), object_pairs_hook=reject_duplicate_keys
    )
    assert mapping
    for filename in mapping.values():
        path = ROOT / filename
        assert path.is_file(), path
        with Image.open(path) as image:
            width, height = image.size
            assert (width, height) == (256, 256), path
            assert image.format == "PNG", path
            assert image.mode == "RGBA", path
            image.verify()
    assert len(mapping) == len(set(mapping))
    print(
        f"validated {len(set(mapping.values()))} assets for {len(mapping)} Sanity URLs"
    )


if __name__ == "__main__":
    main()
```

Exact checks performed, in order (`assets/block-logos/validate.py:21-37`):

| Step | Exact assertion / call | Parameter names |
|---|---|---|
| Parse mapping | `json.loads(MAPPING.read_text(), object_pairs_hook=reject_duplicate_keys)` | `pairs: list[tuple[str, str]]`, `key`, `value`, `mapping` |
| Non-empty | `assert mapping` | `mapping: dict[str, str]` |
| File exists | `assert path.is_file()` where `path = ROOT / filename` | `filename`, `path` |
| Dimensions | `assert (width, height) == (256, 256)` where `width, height = image.size` | `width`, `height`, `image.size` |
| Format | `assert image.format == "PNG"` | `image.format` |
| Channels | `assert image.mode == "RGBA"` | `image.mode` |
| Integrity | `image.verify()` | `image` |
| Summary | `print(f"validated {len(set(mapping.values()))} assets for {len(mapping)} Sanity URLs")` | — |

No truncated files are noted in the chunk; both listed source files are shown in full.

**Covers:** `assets/block-logos/mapping.json`, `assets/block-logos/validate.py`
