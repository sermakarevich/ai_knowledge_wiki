> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Internal
**In one sentence:** The `internal` component captured in this chunk provides the embedded documentation filesystem through `internal/embeddocs`.
## Key points
- The component declares the Go package `embeddocs` in `internal/embeddocs/docs.go` (`internal/embeddocs/docs.go:1`).
- It imports the standard-library packages `embed` and `io/fs` to support compile-time file embedding and filesystem abstraction (`internal/embeddocs/docs.go:3-6`).
- It uses a `//go:embed website/pages/docs/*` directive to embed the docs tree into the binary (`internal/embeddocs/docs.go:8`).
- It stores the embedded tree in the package-level variable `EmbeddedDocs` of type `embed.FS` (`internal/embeddocs/docs.go:9`).
- It exposes the function `GetDocsFS() (fs.FS, error)` as the accessor for the embedded docs filesystem (`internal/embeddocs/docs.go:12`).
- `GetDocsFS` returns `fs.Sub(EmbeddedDocs, "website/pages/docs")`, i.e. a sub-filesystem rooted at `website/pages/docs` (`internal/embeddocs/docs.go:13`).
- No other files, symbols, configuration, or flags are present in this chunk; the chunk contains exactly this one 15-line source file (`internal/embeddocs/docs.go:1-15`).
---
## Embeddocs embedded-docs filesystem
The only module in this chunk is `internal/embeddocs`, defined in `internal/embeddocs/docs.go` (`internal/embeddocs/docs.go:1-15`).

Verbatim excerpt (`internal/embeddocs/docs.go:1-15`):

```go
package embeddocs

import (
	"embed"
	"io/fs"
)

//go:embed website/pages/docs/*
var EmbeddedDocs embed.FS

// GetDocsFS returns the embedded docs filesystem
func GetDocsFS() (fs.FS, error) {
	return fs.Sub(EmbeddedDocs, "website/pages/docs")
}
```

`GetDocsFS` takes no parameters and returns `(fs.FS, error)` (`internal/embeddocs/docs.go:12`); its body delegates to `fs.Sub` with arguments `EmbeddedDocs` and the literal path `"website/pages/docs"` (`internal/embeddocs/docs.go:13`). There are no config values or flags in this file, so no config table applies. No truncated files are noted in the chunk.

**Covers:** `internal/embeddocs/docs.go`
