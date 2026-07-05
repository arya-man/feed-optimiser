# MESHA Design System

**Source repository:** [github.com/vgoats/website](https://github.com/vgoats/website)

MESHA is a premium livestock exchange for whole-goat ownership. Users buy real goats on managed farms in India — the goat is the asset. MESHA is not crypto, not tokens, not fractional shares, and not a generic farm product.

The website has four public routes: `/` (Home/Story), `/parks` (Our Parks), `/technology` (Technology), `/about` (Who We Are). It is a single responsive Vite + React + TypeScript + Tailwind app deployed on Firebase Hosting.

---

## Sources

- **GitHub:** [github.com/vgoats/website](https://github.com/vgoats/website) — full production codebase with all component source, styles, config, and documentation
- **Docs:** `docs/WEBSITE_OPERATING_MANUAL.md` — exhaustive guide to routes, components, typography, frozen decisions, media pipeline, and QA matrix
- No Figma file was provided. All design values were sourced directly from code.

---

## CONTENT FUNDAMENTALS

**Tone:** Premium, cinematic, restrained, regal, trustworthy. Direct and credible — never startup-hype, never overexplaining.

**Voice:**
- Third-person brand references: "MESHA", "Mesha" (both used — "Mesha" for the softer brand-name moments, "MESHA" for product/institutional contexts)
- Sentences are declarative and short: *"The animal is the technology."* *"Not inherited. Earned."*
- Numbers lead where possible: *"99%+ accuracy", "100k+ images", "1 lakh goats", "₹120 Cr+"*
- No em dashes except the brand-voice quote form: *"That's the foundation − and the standard."*

**Casing:**
- Nav links, kickers, eyebrows: `UPPERCASE` with wide letter-spacing
- Headings: sentence case (not title case)
- CTAs: sentence case — *"Invest in the expansion"*, *"Investors"*

**Emoji:** Never used.

**Forbidden framings:**
- Crypto / tokens / fractional shares / gold / coins / cash
- Cartoon farm imagery or charity language
- Generic finance or investment fund language

**Specific examples of approved copy:**
- *"Industrializing goat breeding, naturally."*
- *"Earned credibility, the hard way."*
- *"building real things in the real world."*
- *"The operating system for industrialising mutton."*
- *"Aadhar for goats and sheep."*
- *"Goats grow. Gold sits."* (exchange beat, unused in current build)

---

## VISUAL FOUNDATIONS

### Colors
- **MESHA Green** `#7AC943` — primary brand accent. Used for invest CTAs, borders, kickers, active nav underlines, glow effects. Never neon or cartoon-bright — it sits against near-black so it reads as organic and premium.
- **Antique Brass** `#B7A66F` — restrained shimmer only. Appears as a subtle highlight sweep inside invest buttons and as faint corner radials in panels. Never used as a button fill or dominant color.
- **Black / Near-black** `#000000`, `#030403`, `#0A0D09` — page backgrounds. Near-black sections have a very subtle green-tinted warmth.
- **Ivory** `#F7FFF2` — primary text. Slightly warm-green tint, not pure white.
- **White opacity scale** — body text uses `rgba(255,255,255,0.82)`, secondary `0.68`, muted `0.58`, subtle `0.34`. Pure `#fff` appears only for hover states on buttons.

### Typography
Three font families, each with a specific role:
- **Plus Jakarta Sans** — body copy, UI, navigation, kickers, buttons. Weights 400–700.
- **Cormorant Garamond** — italic display moments only. **Always bold (700), always italic.** Used for hero title, section headings, card titles, pull quotes. This is the emotional core of the brand voice in type.
- **Source Serif 4** — non-italic serif moments: the Devanagari brand mark glyph "मे" in its circular pill. Weight 400.

Key sizing:
- Hero display: `clamp(3rem, 9vw, 8.45rem)` green "Mesha" + `clamp(2.6rem, 7.8vw, 6.8rem)` white tagline
- Section titles: `clamp(2.85rem, 10vw, 6.9rem)` bold italic
- Kicker/eyebrow: `0.72–0.82rem`, semibold, `tracking-[0.28em]`, uppercase, green
- Nav links: `0.72rem`, semibold, `tracking-[0.22em]`, uppercase
- Body lead: `clamp(1.45rem, 2.6vw, 2.35rem)`, medium
- Body: `1rem–1.2rem`, regular, `line-height: 1.65`

### Backgrounds & Imagery
- Full-bleed video and photography at the base of every hero section (cinematic dark imagery of goats, farms, hardware).
- Images: `buck.png` (technology page bg), `buck-frontal.png` (story final beat), `scrawny.png` (story first beat), `hero-poster.jpg` (home hero), `story-poster.jpg`.
- No illustrations, no hand-drawn elements, no patterns.
- **Radial gradient overlays** in every section — top-left green `rgba(122,201,67,0.08-0.12)`, bottom-right brass `rgba(183,166,111,0.06-0.08)`.
- **Cinematic grade** — `linear-gradient` vignette darkening all four edges, stronger at top and bottom.
- **Noise texture** — `noise-layer` class at `opacity: 0.03–0.08`, `mix-blend-mode: screen`, 3px grid background-image. Used on every major section.
- **Subtle grid overlay** — used on technology page: `rgba(122,201,67,0.05)` 1px lines at 70–76px spacing, opacity 0.14–0.18.

### Glass Surfaces
Five distinct glass utilities (see `tokens/glass.css`):
- `liquid-glass` — minimal, floating elements
- `liquid-glass-strong` — heavier dark base with gradient border mask
- `cinema-glass` — editorial panels, feature cards
- `story-glass` — story overlays, technology panels (most commonly used)
- `cinema-glass-nav` — navigation bar (dark, opaque, green-tinted border)

All use `backdrop-filter: blur()` + `border` + `box-shadow`. Touch devices fall back to opaque backgrounds. The border is achieved via gradient mask pseudo-element, not a solid border-color.

### Animations & Motion
- **Primary easing:** `cubic-bezier(0.16, 1, 0.3, 1)` — spring-like settle. Used for reveals, menu open, presence panels.
- **Menu easing:** `cubic-bezier(0.22, 1, 0.36, 1)` — smooth spring for mobile nav.
- **Reveal pattern:** `opacity: 0; transform: translateY(22px)` → `.is-in` class → `opacity: 1; transform: none`. Duration 600ms. Stagger via `data-delay` 0/1/2/3 → 0 / 0.08 / 0.16 / 0.24s.
- **Invest shimmer:** `::after` pseudo-element with brass/ivory gradient sweeps across button at 3.2s loop. `translateX(-115%) skewX(-18deg)` → `translateX(115%)`.
- **Word rise:** words animate in with `translateY(0.5em)` → `0` over 0.5s for hero text.
- **Hero video drift:** 28s `ease-in-out infinite alternate` gentle scale + translate for ambient hero video.
- Touch/coarse pointer: animations disabled for performance.

### Hover & Press States
- **Invest buttons:** `background: #7AC943` → hover `background: #fff`.
- **Nav links:** opacity `0.54` → `0.86` on hover; active = white + green underline rule.
- **Footer nav links:** `rgba(255,255,255,0.08)` border + subtle bg → hover `rgba(122,201,67,0.28)` border + `rgba(122,201,67,0.08)` bg.
- **No shrink/scale press states** — transitions are color and opacity only.

### Corner Radii
- `9999px` — nav bar, buttons, mark glyph pill
- `1rem` (16px) — inner proof grids, small panels
- `1.25rem` — story glass cards, tech panels
- `1.5–1.65rem` — larger editorial cards, credibility cards
- No sharp corners anywhere in the UI.

### Shadows
- Glass cards: `0 22px 70px rgba(0,0,0,0.28-0.3)` outer shadow + `inset 0 1px 0 rgba(255,255,255,0.09-0.13)` top highlight.
- Green glow: `0 0 48px rgba(122,201,67,0.16)` on mark glyph.
- Invest button: `0 0 34px rgba(122,201,67,0.18)` on large CTAs.

### Layout
- Safe copy zone: `min(92vw, 760px)` centered
- Content zone: `min(94vw, 1120px)` centered
- Max-width: `80rem` (1280px) for section grids
- Sections use `padding: 5–7rem 2rem` top/bottom
- Grid layouts: `0.7fr 1.3fr`, `0.82fr 1.18fr`, `1fr 1fr` — all use CSS grid with `gap`

### Color Vibe of Imagery
Dark, desaturated (filter: `saturate(0.7–0.78) contrast(1.1–1.15)`), opacity 0.28–0.42 against near-black. The imagery creates atmosphere — it never competes with the HTML content. Cool-to-neutral tones. No warm golden agricultural imagery.

### Transparency & Blur
Blur used sparingly at `2–4px` for glass surfaces. Only ever on cards/nav — never on body copy or primary content.

---

## ICONOGRAPHY

No icon system is used. No icon font, no SVG icon library, no emoji.

The only visual glyph in the brand is the **Devanagari "मे" character** rendered in Source Serif 4 inside the circular mark pill. This is not an icon — it is the brand mark.

Navigation arrows in footer links use the plain text `→` character (HTML `→`).

No CDN icon library is referenced. No Unicode characters are used as decorative icons.

**Intentional additions:** None.

---

## FILE INDEX

```
styles.css                     — global entry point (@import only)
tokens/
  colors.css                   — brand + semantic color tokens
  typography.css               — @font-face + type scale tokens
  spacing.css                  — spacing scale + border radius tokens
  glass.css                    — glass utility classes
  animation.css                — easing, reveal, shimmer, keyframes
assets/
  fonts/                       — Plus Jakarta Sans, Cormorant Garamond, Source Serif 4 (woff2)
  images/                      — buck.png, buck-frontal.png, hero-poster.jpg,
                                 mesha-logo-original.png, scrawny.png,
                                 story-poster.jpg, favicon-32x32.png
guidelines/
  colors-brand.card.html       — Green + Brass + Ivory swatches
  colors-backgrounds.card.html — Background scale
  colors-text.card.html        — Text opacity scale
  type-display.card.html       — Cormorant Garamond hero display
  type-headings.card.html      — Section heading sizes
  type-body.card.html          — Plus Jakarta Sans body + kickers
  type-brand-mark.card.html    — Source Serif 4 + mark glyph
  spacing-scale.card.html      — 4px spacing scale
  spacing-radius.card.html     — Corner radii + border system
  glass-surfaces.card.html     — All glass variants
  animation.card.html          — Easing + durations + shimmer demo
  brand-noise.card.html        — Noise texture + cinematic grade
  brand-buttons.card.html      — Button states + glint
  brand-nav.card.html          — Nav bar specimen
components/
  core/
    Button.jsx / .d.ts / .prompt.md       — Primary, ghost, outline buttons
    MeshaMark.jsx / .d.ts / .prompt.md    — Brand mark + wordmark
    GlassCard.jsx / .d.ts / .prompt.md    — Glass surface container
    HeroLabelTabs.jsx / .d.ts / .prompt.md — Hero underline label tabs
    Nav.jsx / .d.ts / .prompt.md          — Cinema-glass navigation bar
    core.card.html                         — Component showcase card
ui_kits/
  website/
    index.html                 — 4-route clickable prototype (Home, Parks, Technology, About)
readme.md                      — this file
SKILL.md                       — agent skill descriptor
```

### Components
- **Button** — Primary (green), ghost (green outline), outline (dim white). Invest shimmer glint included.
- **MeshaMark** — Devanagari circular glyph + wordmark. Full and compact variants.
- **GlassCard** — Wrapper for all five glass surface variants.
- **HeroLabelTabs** — Centered underline tabs (Genetics / Breeding / Genomics / Technology).
- **Nav** — Fixed cinema-glass pill navigation with active underline + Investors CTA.

### UI Kits
- **Website** (`ui_kits/website/index.html`) — Full clickable 4-route prototype of the MESHA website: Home hero + exchange card, Parks (CBE / CPT / Hindupur), Technology (hero, biology, FaceID, exchange), About (credibility + standard). State persists in `localStorage`.

---

## NOTES & CAVEATS

- **No Figma provided.** All design values were extracted directly from the GitHub codebase. If you have Figma access, reviewing it may surface additional component states or spacing details not captured here.
- **Video assets not included.** The story film, hero video, and parks videos are generated MP4s not present in the GitHub repo. The UI kit uses static poster images as fallbacks.
- **Fonts are self-hosted** from the production repo. The subset covers Latin only (U+0000–00FF + common extras). Devanagari characters beyond "मे" may not render in the woff2 subset — the mark glyph works because it falls in the Source Serif 4 font at system-level fallback for that character range.
- **mesha-logo-original.png** is included in `assets/images/` — this appears to be a full raster logo file. It was not used in the production codebase (which uses the inline Devanagari glyph approach); it may be an earlier logo version.
