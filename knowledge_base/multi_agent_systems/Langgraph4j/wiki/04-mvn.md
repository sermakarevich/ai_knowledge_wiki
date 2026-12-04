> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .mvn
**In one sentence:** The `.mvn` component pins how Maven runs and which Maven distribution the wrapper fetches for this repo.
## Key points
- The component consists of exactly 2 source files: `.mvn/maven.config` and `.mvn/wrapper/maven-wrapper.properties` (04-mvn.md:5-12).
- `.mvn/maven.config` contains a single line, `--threads=1C`, enabling parallel builds scaled to one thread per CPU core (`.mvn/maven.config:1`).
- `.mvn/wrapper/maven-wrapper.properties` pins `wrapperVersion=3.3.2` (`.mvn/wrapper/maven-wrapper.properties:17`).
- The same file sets `distributionType=only-script`, so the wrapper supplies only the launch script behavior (`.mvn/wrapper/maven-wrapper.properties:18`).
- The same file sets `distributionUrl` to the Maven 4.0.0-rc-3 binary ZIP on `repo.maven.apache.org/maven2` (`.mvn/wrapper/maven-wrapper.properties:19`).
- The wrapper properties file carries an Apache Software Foundation Apache-2.0 license header covering the first 16 lines (`.mvn/wrapper/maven-wrapper.properties:1-16`).
- No truncated files are noted in the chunk; both files are shown in full (04-mvn.md:5-12).
---
## maven.config
Build-level Maven flag (`.mvn/maven.config:1`):

```
--threads=1C
```

| Flag | Value | Effect |
|---|---|---|
| `--threads` | `1C` | One build thread per CPU core (parallel build) (`.mvn/maven.config:1`) |

## wrapper/maven-wrapper.properties
Wrapper bootstrap configuration (`.mvn/wrapper/maven-wrapper.properties:17-19`):

```
wrapperVersion=3.3.2
distributionType=only-script
distributionUrl=https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/4.0.0-rc-3/apache-maven-4.0.0-rc-3-bin.zip
```

| Key | Value | Meaning |
|---|---|---|
| `wrapperVersion` | `3.3.2` | Version of the Maven wrapper machinery (`.mvn/wrapper/maven-wrapper.properties:17`) |
| `distributionType` | `only-script` | Wrapper provides only the script, not a bundled distribution (`.mvn/wrapper/maven-wrapper.properties:18`) |
| `distributionUrl` | `https://repo.maven.apache.org/maven2/org/apache/maven/apache-maven/4.0.0-rc-3/apache-maven-4.0.0-rc-3-bin.zip` | Download location of the Apache Maven 4.0.0-rc-3 binary ZIP (`.mvn/wrapper/maven-wrapper.properties:19`) |

License header is the standard ASF Apache-2.0 grant (`http://www.apache.org/licenses/LICENSE-2.0`, `AS IS` without warranties) (`.mvn/wrapper/maven-wrapper.properties:1-16`).

**Covers:** `.mvn/maven.config`, `.mvn/wrapper/maven-wrapper.properties`
