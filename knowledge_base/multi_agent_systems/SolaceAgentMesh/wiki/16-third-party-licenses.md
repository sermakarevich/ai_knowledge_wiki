[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# THIRD_PARTY_LICENSES
**In one sentence:** Provides third-party license attribution and usage terms for the optional LibreOffice dependency that SAM uses for Office-to-PDF document conversion.
## Key points
- Documents LibreOffice as a free and open-source office suite by The Document Foundation installed as a separate application alongside SAM to provide DOCX, PPTX, XLSX to PDF conversion (THIRD_PARTY_LICENSES/LIBREOFFICE.md:3-5).
- States LibreOffice is NOT bundled by default and is only installed when explicitly requested via the `INSTALL_LIBREOFFICE=true` build argument (THIRD_PARTY_LICENSES/LIBREOFFICE.md:7).
- Identifies the license as Mozilla Public License Version 2.0 (MPL-2.0), with some components also available under the GNU Lesser General Public License (LGPL) (THIRD_PARTY_LICENSES/LIBREOFFICE.md:9-13).
- Points to the full MPL-2.0 text at `https://www.mozilla.org/en-US/MPL/2.0/` and the LGPL text at `https://www.gnu.org/licenses/lgpl-3.0.html` (THIRD_PARTY_LICENSES/LIBREOFFICE.md:15-23).
- Lists LibreOffice source locations as the official website, git repository, and Debian source packages via `apt-get source libreoffice-writer-nogui` (THIRD_PARTY_LICENSES/LIBREOFFICE.md:25-30).
- Describes usage as headless mode via the `soffice` binary with `--headless --convert-to pdf` flags to convert Office documents to PDF for in-browser preview, with no modifications to LibreOffice source (THIRD_PARTY_LICENSES/LIBREOFFICE.md:32-36).
- Names the exact unmodified Debian packages installed as-is: `libreoffice-writer-nogui`, `libreoffice-impress-nogui`, `libreoffice-calc-nogui` (THIRD_PARTY_LICENSES/LIBREOFFICE.md:36-39).
---
## Optional installation
SAM builds install unmodified LibreOffice packages from Debian as a **separate application** only when requested (THIRD_PARTY_LICENSES/LIBREOFFICE.md:3-7):

> When the SAM Docker image is built with `INSTALL_LIBREOFFICE=true`, the unmodified LibreOffice packages from Debian are installed as a **separate application** alongside SAM to provide document conversion capabilities (DOCX, PPTX, XLSX to PDF).

> **Important:** LibreOffice is NOT bundled by default. It is only installed when explicitly requested via the `INSTALL_LIBREOFFICE=true` build argument.

| Flag / setting | Meaning |
|---|---|
| `INSTALL_LIBREOFFICE=true` | Docker image build argument that opts into installing LibreOffice (THIRD_PARTY_LICENSES/LIBREOFFICE.md:5-7) |

## License
LibreOffice licensing terms stated verbatim (THIRD_PARTY_LICENSES/LIBREOFFICE.md:9-23):

> LibreOffice is licensed under the **Mozilla Public License Version 2.0 (MPL-2.0)**.

> Some components may also be available under the GNU Lesser General Public License (LGPL).

| License | Full-text location |
|---|---|
| MPL-2.0 | https://www.mozilla.org/en-US/MPL/2.0/ (THIRD_PARTY_LICENSES/LIBREOFFICE.md:15-18) |
| LGPL | https://www.gnu.org/licenses/lgpl-3.0.html (THIRD_PARTY_LICENSES/LIBREOFFICE.md:20-23) |

## Source code
Source-code provenance given verbatim (THIRD_PARTY_LICENSES/LIBREOFFICE.md:25-30):

- **Official website:** https://www.libreoffice.org/download/source-code/
- **Git repository:** https://git.libreoffice.org/core
- **Debian source packages:** Available via `apt-get source libreoffice-writer-nogui` (when using Debian-based images)

## How LibreOffice is used
Headless conversion usage stated verbatim (THIRD_PARTY_LICENSES/LIBREOFFICE.md:32-39):

> SAM uses LibreOffice in **headless mode** via command-line interface to convert Office documents (DOCX, PPTX, XLSX) to PDF format for in-browser preview. The conversion is performed by calling the `soffice` binary with the `--headless --convert-to pdf` flags.

> No modifications have been made to LibreOffice's source code. The standard Debian packages are installed as-is:
> - `libreoffice-writer-nogui`
> - `libreoffice-impress-nogui`
> - `libreoffice-calc-nogui`

| Parameter | Value / purpose |
|---|---|
| `soffice` | Binary invoked for conversion (THIRD_PARTY_LICENSES/LIBREOFFICE.md:34) |
| `--headless` | Flag for headless-mode conversion (THIRD_PARTY_LICENSES/LIBREOFFICE.md:34) |
| `--convert-to pdf` | Flag selecting PDF output (THIRD_PARTY_LICENSES/LIBREOFFICE.md:34) |

## Additional information
Reference links listed verbatim (THIRD_PARTY_LICENSES/LIBREOFFICE.md:41-49):

- **LibreOffice Official Website:** https://www.libreoffice.org/
- **The Document Foundation:** https://www.documentfoundation.org/
- **LibreOffice License FAQ:** https://www.libreoffice.org/about-us/licenses/

> *This notice is provided in compliance with LibreOffice's licensing requirements. LibreOffice is a trademark of The Document Foundation.*

No truncated files were noted in the chunk; the single covered file is presented in full (50 lines).

**Covers:** `THIRD_PARTY_LICENSES/LIBREOFFICE.md`
