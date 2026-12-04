[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Website
**In one sentence:** The `website/` directory is a Next.js static-export marketing/download site that renders the Burr landing page and Apache release-download pages from React components plus a central content-data module.
## Key points
- The site builds as a static export with `output: "export"`, `basePath: process.env.NEXT_PUBLIC_BASE_PATH || ""`, and `images: { unoptimized: true }` (10-website.md:74-80).
- Package identity is `"name": "burr-website"` with scripts `dev: next dev`, `build: next build`, `start: next start`, `lint: next lint` and runtime deps `next ^15.5.24`, `react ^19.0.0`, `motion ^12.37.0`, `shiki ^3.2.0` (10-website.md:88-123).
- The landing `Home()` composes exactly `Navbar / Hero / CodeTabs / Features / Integrations / Testimonials / Community / Footer` inside `<main>` (10-website.md:844-859).
- The `/downloads` route derives per-release artifacts from `ARTIFACT_TEMPLATES` via `artifactsFor(version)`, serves tarballs through `MIRROR_BASE` + `?action=download` and signatures/checksums via `DIST_BASE` with `.asc` / `.sha512` suffixes (10-website.md:225-277, 10-website.md:339-361).
- All landing copy lives in `src/lib/constants.ts`: `NAV_LINKS` (5 entries), `FEATURES` (6 entries), `INTEGRATIONS` (10 entries), `TESTIMONIALS` (7 entries), and `CODE_SNIPPETS` keyed `chatbot | agent | statemachine` (10-website.md:3940-4136).
- Code samples are highlighted client-side with `shiki` (`themes: ["github-dark"]`, `langs: ["python"]`) over three tabs `chatbot.py / agents.py / counter.py`, with copy-to-clipboard and a `BorderBeam size={250} duration={10}` frame (10-website.md:893-919, 10-website.md:948-954).
- The footer carries the required ASF incubator disclaimer and trademark notice, plus four link columns `Project / Resources / Community / Apache` (10-website.md:1263-1303, 10-website.md:1346-1380).
---
## Build and project config
Static-export configuration is verbatim (10-website.md:74-80):
```js
const nextConfig = {
  output: "export",
  basePath: process.env.NEXT_PUBLIC_BASE_PATH || "",
  images: {
    unoptimized: true,
  },
};
```
`package.json` scripts table (10-website.md:92-97):

| Script | Command |
|---|---|
| `dev` | `next dev` |
| `build` | `next build` |
| `start` | `next start` |
| `lint` | `next lint` |

Key dependencies pinned in chunk (10-website.md:98-123): `@base-ui/react ^1.3.0`, `class-variance-authority ^0.7.1`, `clsx ^2.1.1`, `lucide-react ^0.475.0`, `motion ^12.37.0`, `next ^15.5.24`, `next-themes ^0.4.6`, `react ^19.0.0`, `react-dom ^19.0.0`, `shadcn ^4.0.8`, `shiki ^3.2.0`, `tailwind-merge ^3.5.0`, `tw-animate-css ^1.4.0`.
shadcn wiring in `components.json` sets `"style": "base-nova"`, `"rsc": true`, `"tsx": true`, `"iconLibrary": "lucide"` and aliases `components: @/components`, `utils: @/lib/utils`, `ui: @/components/ui`, `lib: @/lib`, `hooks: @/hooks` (10-website.md:24-48). TypeScript resolves `"@/*": ["./src/*"]` with `"jsx": "preserve"`, `"moduleResolution": "bundler"` (10-website.md:4173-4194). PostCSS loads only `"@tailwindcss/postcss": {}` (10-website.md:148-154). `.gitignore` excludes `node_modules/`, `.next/`, `out/`, `*.tsbuildinfo`, `next-env.d.ts`, `public/docs/` but re-includes `!src/app/downloads/` so the `/downloads` route is not hidden by the repo-root `downloads/` rule (10-website.md:8-19).

## App shell, routing, and theme
`src/app/layout.tsx` exports `metadata.title = "Apache Burr (Incubating) - Build Reliable AI Agents and Applications"` with `openGraph.type = "website"`, loads `Geist({subsets:['latin'],variable:'--font-sans'})` plus Inter/JetBrains Mono via Google Fonts, sets favicon `href={`${process.env.NEXT_PUBLIC_BASE_PATH || ""}/burr_logo.svg`}`, and wraps `{children}` in `<ThemeProvider>` (10-website.md:777-810). `src/app/page.tsx` `Home()` renders `Navbar`, then `Hero`, `CodeTabs`, `Features`, `Integrations`, `Testimonials`, `Community`, then `Footer` (10-website.md:844-859). `ThemeProvider` is verbatim (10-website.md:1994-2000):
```tsx
export function ThemeProvider({ children }: { children: React.ReactNode }) {
  return (
    <NextThemesProvider attribute="class" defaultTheme="light" enableSystem>
      {children}
    </NextThemesProvider>
  );
}
```
`src/lib/utils.ts` exports `cn(...inputs: ClassValue[]) { return twMerge(clsx(inputs)); }` (10-website.md:4164-4166). `globals.css` imports `tailwindcss`, `tw-animate-css`, `shadcn/tailwind.css`, defines `@custom-variant dark (&:is(.dark *))`, `@theme` colors `--color-primary: #7B2FBE`, `--color-secondary: #F5A623`, `--color-accent: #E8446D`, fonts `Inter` / `JetBrains Mono`, `:root` / `.dark` card/bg/muted variables, `scroll-behavior: smooth`, `.testimonial-track` 40s scroll animation, `.code-block pre` padding/typography, and inline marquee/shimmer keyframes (10-website.md:504-746).

## Downloads and releases page
`src/app/downloads/page.tsx` sets `metadata.title = "Download — Apache Burr (Incubating)"` (10-website.md:184-188) and defines constants `PYPI_URL`, `EXAMPLES_URL = ${GITHUB_REPO}/tree/main/examples`, `MIRROR_BASE = "https://www.apache.org/dyn/closer.lua/incubator/burr"`, `DIST_BASE = "https://downloads.apache.org/incubator/burr"`, `KEYS_URL`, `ARCHIVE_URL`, `VERIFY_DOC_URL`, `RELEASE_POLICY_URL` (10-website.md:190-200). Release model (10-website.md:207-223):
```ts
type Artifact = { filename: string; label: string; description: string; };
type Release = { version: string; date: string; note?: string; };
type ArtifactTemplate = {
  label: string;
  filename: (version: string) => string;
  description: (version: string) => string;
};
```
Templates (10-website.md:225-244):

| Label | `filename(version)` | Description |
|---|---|---|
| `Source release` | `apache-burr-${v}-incubating-src.tar.gz` | `The official source release. This is the artifact voted on by the IPMC.` |
| `Python sdist` | `apache-burr-${v}-incubating-sdist.tar.gz` | `Python source distribution used by flit to build the wheel. Convenience artifact.` |
| `Python wheel` | `apache_burr-${v}-py3-none-any.whl` | `Pre-built Python wheel. Convenience binary, also published on PyPI as apache-burr ${v}.` |

Seeded `RELEASES` are `0.43.0 / August 25, 2026` (with CLI-extras Python-3.10+ caveat), `0.42.0 / May 9, 2026`, `0.41.0 / January 2026` (with wheel-packaging caveat); comment says `To add a release, prepend an entry. The first entry is rendered as "Latest".` with `const LATEST = RELEASES[0]` (10-website.md:246-269). URL helpers are verbatim (10-website.md:271-277):
```ts
function mirrorUrl(version: string, filename: string): string {
  return `${MIRROR_BASE}/${version}/${filename}?action=download`;
}
function directUrl(version: string, filename: string, ext: string): string {
  return `${DIST_BASE}/${version}/${filename}.${ext}`;
}
```
`ReleaseSection({ release, isLatest }: { release: Release; isLatest: boolean })` renders `id={`release-${release.version}`}`, a `Latest` pill when `isLatest`, a `Note:` callout when `release.note`, and a 4-column table `Artifact / Download / Signature / Checksum` where Download uses `mirrorUrl(...)`, Signature appends `"asc"`, Checksum appends `"sha512"` (10-website.md:279-383). `LinkCard({ href, title, description, external = true }: { href: string; title: string; description: string; external?: boolean })` renders an external anchor card (10-website.md:385-407). `DownloadsPage()` renders `Navbar`, header `Get Apache Burr (incubating)`, an Install card with `pip install apache-burr`, `pip install "apache-burr[learn]"`, `pip install "apache-burr==${LATEST.version}"`, and a Run-the-UI card with `burr` opening `http://localhost:7241` (10-website.md:409-478). The chunk truncates the remainder of this file after that point (10-website.md:479).

## Landing sections
`Navbar` (`src/components/Navbar.tsx`) is `"use client"`, holds `mobileOpen`, `stars: string | null`, `scrolled`, `theme`, `mounted`, fetches `https://api.github.com/repos/apache/burr` and formats `stargazers_count >= 1000` as `${(n/1000).toFixed(1)}k`, adds a scroll listener `setScrolled(window.scrollY > 10)`, renders logo `${BASE_PATH}/burr_logo.svg` + `Apache Burr Incubating`, maps `NAV_LINKS`, shows Discord/GitHub/theme-toggle on desktop and a hamburger + collapsible mobile menu (10-website.md:1687-1837). `Hero` (`src/components/Hero.tsx`) defaults `stars` to `1500`, fetches the same GitHub endpoint for `stargazers_count`, renders badge `Apache Incubating Project`, H1 `Build reliable AI agents and applications`, CTAs `Get Started` (`ShimmerButton shimmerColor="#ffffff" shimmerSize="0.05em" background="rgba(123, 47, 190, 1)" borderRadius="12px"`) linking `DOCS_URL` and `View on GitHub` linking `GITHUB_REPO`, plus stats `NumberTicker value={stars}`, `value={500} k+ PyPI Downloads`, `value={700} + Discord Members` (10-website.md:1422-1544). `CodeTabs` defines `TABS = [{key:"chatbot",label:"Chatbot",file:"chatbot.py"},{key:"agent",label:"Multi-Agent",file:"agents.py"},{key:"statemachine",label:"State Machine",file:"counter.py"}]`, state `active/copied/highlighted`, `useEffect` dynamic `import("shiki")` → `createHighlighter({themes:["github-dark"],langs:["python"]})` → `highlighter.codeToHtml(code,{lang:"python",theme:"github-dark"})`, copy via `navigator.clipboard.writeText(CODE_SNIPPETS[active])`, terminal chrome with traffic lights, `BorderBeam size={250} duration={10} colorFrom="#7B2FBE" colorTo="#F5A623" borderWidth={1.5}`, and footer `Python 3.12 / UTF-8 / burr >= 0.30` (10-website.md:893-1042). `Features` maps `FEATURES` through `iconMap: Record<string, React.ElementType> = { Database, Eye, UserCheck, Zap, GitBranch, FlaskConical }` into `id="features"` cards with heading `Everything you need to build AI applications` (10-website.md:1188-1236). `Integrations` splits `firstRow = INTEGRATIONS.slice(0, 5)` and `secondRow = INTEGRATIONS.slice(5)`, renders two `Marquee pauseOnHover [--duration:30s]` rows (second `reverse`), each card `w-[260px]` with `INTEGRATION_ICONS[name]` / `INTEGRATION_COLORS[name]` and `name + category`, plus `View all integrations` link to `DOCS_URL` (10-website.md:1577-1654). `Testimonials` defines `TestimonialCard({ name, title, company, quote, logo }: (typeof TESTIMONIALS)[0])` as `w-[380px]` quote card with initial-letter avatar, dedupes `companies = TESTIMONIALS.filter((t) => t.logo)`, shows company badges with `onError` fallback hiding broken logos, then `Marquee pauseOnHover [--duration:45s] [--gap:1.5rem]` over `TESTIMONIALS` (10-website.md:1869-1965). `Community` defines `LINKS = [{Discord,Chat with maintainers...},{GitHub,Star the repo...},{Twitter / X,Follow for updates...}]` with gradient pairs `#5865F2→#7B2FBE`, `#6e7681→#30363d`, `#1DA1F2→#7B2FBE`, rendered as `MagicCard gradientSize={200} gradientOpacity={0.12}` cards in `id="community"` (10-website.md:1074-1150). `Footer` defines `COLUMNS = [{Project:[Features,Integrations,Roadmap,Changelog]},{Resources:[Documentation,Examples,YouTube]},{Community:[Discord,GitHub,Twitter / X,Contributing]},{Apache:[Apache Homepage,Incubator,License,Thanks,Security,Sponsorship,Privacy Policy,Events]}]`, renders logo `${BASE_PATH}/burr_logo.svg`, `© {new Date().getFullYear()} The Apache Software Foundation`, the incubation-status paragraph, and the trademarks paragraph naming `Apache Burr, Burr, Apache, the Apache feather logo, and the Apache Burr project logo` (10-website.md:1263-1385).

## Content data (`src/lib/constants.ts`)
Base links are verbatim (10-website.md:3933-3938): `BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH || ""`, `GITHUB_REPO = "https://github.com/apache/burr"`, `DOCS_URL = "/docs"`, `DISCORD_URL = "https://discord.gg/6Zy2DwP4f3"`, `TWITTER_URL = "https://x.com/burr_framework"`. `NAV_LINKS` (10-website.md:3940-3946):

| Label | Href | External |
|---|---|---|
| `Features` | `/#features` | no |
| `Integrations` | `/#integrations` | no |
| `Community` | `/#community` | no |
| `Download` | `/downloads` | no |
| `Docs` | `/docs` (`DOCS_URL`) | yes |

`FEATURES` titles/icons (10-website.md:3948-3985): `Zap / Simple Python API`, `Eye / Built-in Observability`, `Database / Persistence & State Management`, `UserCheck / Human-in-the-Loop`, `GitBranch / Branching & Parallelism`, `FlaskConical / Testing & Replay`. `INTEGRATIONS` pairs (10-website.md:3987-3998): `OpenAI/LLM`, `Anthropic/LLM`, `LangChain/Framework`, `Hamilton/Framework`, `Streamlit/UI`, `FastAPI/Serving`, `Haystack/Framework`, `Instructor/LLM`, `Pydantic/Validation`, `PostgreSQL/Storage`. `TESTIMONIALS` has 7 entries with `name/title/company/logo/quote` including `logo: null` for CognitiveGraphs and r/LocalLlama and `${BASE_PATH}/logos/taskhuman.svg` for TaskHuman (10-website.md:4000-4057). `CODE_SNIPPETS: Record<"chatbot" | "agent" | "statemachine", string>` contains a chatbot `@action(reads=["messages"], writes=["messages"])` loop, a `plan → execute → synthesize` agent with `.with_transitions(("plan","execute"),("execute","synthesize"))`, and a counter state machine with `should_increment / should_decrement` guards (10-website.md:4059-4136).

## Icons and UI primitives (`src/components/icons/` + `src/components/ui/`)
`IntegrationLogos.tsx` exports `OpenAILogo, AnthropicLogo, GeminiLogo, LangChainLogo, HaystackLogo, HamiltonLogo, FastAPILogo, RayLogo, OpenTelemetryLogo`, each `({ className }: { className?: string })`, plus `INTEGRATION_ICONS` mapping `OpenAI, Anthropic, Google Gemini, LangChain, Haystack, Hamilton, FastAPI, Ray, OpenTelemetry` and `INTEGRATION_COLORS` mapping `#412991, #191919, #8E75B2, #1C3C3C, #26B16E, #7B2FBE, #009688, #028CF0, #F5A800` (10-website.md:2025-2119); the chunk truncates the `LangChainLogo` and `RayLogo` SVG path bodies at 2000 chars (10-website.md:2052, 10-website.md:2084). Shared primitives, all noted `Copied from Magic UI` or `shadcn/ui`: `AnimatedBeam` props `className, containerRef, fromRef, toRef, curvature=0, reverse=false, duration=Math.random()*3+4, delay=0, pathColor="gray", pathWidth=2, pathOpacity=0.2, gradientStartColor="#ffaa40", gradientStopColor="#9c40ff", startXOffset/endXOffset/startYOffset/endYOffset=0` computing `M start Q mid,end` via `ResizeObserver` (10-website.md:2138-2315); `AnimatedShinyText` prop `shimmerWidth=100` via `--shiny-width` (10-website.md:2335-2368); `BlurFade` props `duration=0.4, delay=0, offset=6, direction="down", inView=false, inViewMargin="-50px", blur="6px"` (10-website.md:2394-2425); `BorderBeam` props `size=50, delay=0, duration=6, colorFrom="#ffaa40", colorTo="#9c40ff", reverse=false, initialOffset=0, borderWidth=1` using `--border-beam-width` (10-website.md:2491-2550); `button.tsx` `buttonVariants` with `variant: default|outline|secondary|ghost|destructive|link` and `size: default|xs|sm|lg|icon|icon-xs|icon-sm|icon-lg` over `@base-ui/react/button` (10-website.md:2610-2662); `DotPattern` props `width=16, height=16, x=0, y=0, cx=1, cy=1, cr=1, glow=false` rendering `motion.circle` grid (10-website.md:2694-2748); `IconCloud({ icons, images }: { icons?: React.ReactNode[]; images?: string[] })` rendering a 400×400 draggable canvas with Fibonacci-sphere layout, `offscreen.width/height = 40`, and numbered-circle fallback (10-website.md:2857-3165); `MagicCard` modes `gradient|orb` with `gradientSize=200, gradientColor="#262626", gradientOpacity=0.8, gradientFrom="#9E7AFF", gradientTo="#FE8BBB"` (10-website.md:3190-3243); `Marquee` props `reverse=false, pauseOnHover=false, vertical=false, repeat=4` with `[--duration:40s] [--gap:1rem]` (10-website.md:3414-3453); `NumberTicker` props `value, startValue=0, direction="up", delay=0, decimalPlaces=0` formatting via `Intl.NumberFormat("en-US")` (10-website.md:3502-3518); `Safari` with `SAFARI_WIDTH=1203, SAFARI_HEIGHT=753, SCREEN 1/52/1200/700`, props `url, imageSrc, videoSrc, mode="default"|"simple"` (10-website.md:3582-3612); `ShimmerButton` props `shimmerColor="#ffffff", shimmerSize="0.05em", shimmerDuration="3s", borderRadius="100px", background="rgba(0, 0, 0, 1)"` via `--spread/--shimmer-color/--radius/--speed/--cut/--bg` (10-website.md:3817-3842). The chunk truncates the tail of `safari.tsx` SVG chrome (`... (truncated, 1242 more characters)`, 10-website.md:3801).

**Covers:** `website/.gitignore`, `website/components.json`, `website/next.config.js`, `website/package.json`, `website/postcss.config.mjs`, `website/tsconfig.json`, `website/src/app/downloads/page.tsx`, `website/src/app/globals.css`, `website/src/app/layout.tsx`, `website/src/app/page.tsx`, `website/src/components/CodeTabs.tsx`, `website/src/components/Community.tsx`, `website/src/components/Features.tsx`, `website/src/components/Footer.tsx`, `website/src/components/Hero.tsx`, `website/src/components/Integrations.tsx`, `website/src/components/Navbar.tsx`, `website/src/components/Testimonials.tsx`, `website/src/components/ThemeProvider.tsx`, `website/src/components/icons/IntegrationLogos.tsx`, `website/src/components/ui/animated-beam.tsx`, `website/src/components/ui/animated-shiny-text.tsx`, `website/src/components/ui/blur-fade.tsx`, `website/src/components/ui/border-beam.tsx`, `website/src/components/ui/button.tsx`, `website/src/components/ui/dot-pattern.tsx`, `website/src/components/ui/icon-cloud.tsx`, `website/src/components/ui/magic-card.tsx`, `website/src/components/ui/marquee.tsx`, `website/src/components/ui/number-ticker.tsx`, `website/src/components/ui/safari.tsx`, `website/src/components/ui/shimmer-button.tsx`, `website/src/lib/constants.ts`, `website/src/lib/utils.ts`
