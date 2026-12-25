---
name: Obsidian Engineering
colors:
  surface: '#131313'
  surface-dim: '#131313'
  surface-bright: '#3a3939'
  surface-container-lowest: '#0e0e0e'
  surface-container-low: '#1c1b1b'
  surface-container: '#201f1f'
  surface-container-high: '#2a2a2a'
  surface-container-highest: '#353534'
  on-surface: '#e5e2e1'
  on-surface-variant: '#bccbb9'
  inverse-surface: '#e5e2e1'
  inverse-on-surface: '#313030'
  outline: '#869585'
  outline-variant: '#3d4a3d'
  surface-tint: '#4ae176'
  primary: '#4be277'
  on-primary: '#003915'
  primary-container: '#22c55e'
  on-primary-container: '#004b1e'
  inverse-primary: '#006e2f'
  secondary: '#96d59d'
  on-secondary: '#003915'
  secondary-container: '#175428'
  on-secondary-container: '#89c78f'
  tertiary: '#ffb5ab'
  on-tertiary: '#60130d'
  tertiary-container: '#ff8b7c'
  on-tertiary-container: '#76231b'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#6bff8f'
  primary-fixed-dim: '#4ae176'
  on-primary-fixed: '#002109'
  on-primary-fixed-variant: '#005321'
  secondary-fixed: '#b2f2b7'
  secondary-fixed-dim: '#96d59d'
  on-secondary-fixed: '#002109'
  on-secondary-fixed-variant: '#145126'
  tertiary-fixed: '#ffdad5'
  tertiary-fixed-dim: '#ffb4a9'
  on-tertiary-fixed: '#410001'
  on-tertiary-fixed-variant: '#7f2a21'
  background: '#131313'
  on-background: '#e5e2e1'
  surface-variant: '#353534'
  surface-canvas: '#0A0A0A'
  surface-panel: '#141414'
  surface-elevated: '#1A1A1A'
  border-subtle: '#262626'
  border-strong: '#3F3F46'
  text-primary: '#FAFAFA'
  text-secondary: '#A1A1AA'
  text-muted: '#71717A'
  status-active: '#22C55E'
typography:
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 26px
    fontWeight: '600'
    lineHeight: 34px
    letterSpacing: -0.015em
  headline-md:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '600'
    lineHeight: 28px
    letterSpacing: -0.015em
  headline-sm:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 22px
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 18px
  label-eyebrow:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.08em
  label-code:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-compact: 0.5rem
  margin: 1.5rem
  margin-mobile: 1rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 0.75rem
  space-lg: 1rem
  space-xl: 1.5rem
---

## Brand & Style

This design system embodies disciplined, utility-driven monochrome minimalism engineered for high-focus environments, scientific computing, terminal interfaces, and technical research workspaces. Influenced by Obsidian's knowledge graphs, specialized IDEs, and aerospace instrumentation panels, it prioritizes density, legibility, and architectural precision over decorative flourishes.

The visual direction eliminates arbitrary ornament:
- **Absolute Pragmatism:** Visual elements serve distinct functional purposes. Depth is articulated through surface luminescence and precision hairlines rather than diffused drop shadows or skeuomorphic textures.
- **Monochrome Discipline:** Color saturation is withheld across all structural tiers to prevent cognitive fatigue during prolonged analysis sessions. Color exists exclusively as an active runtime signal (such as operational status or compiled state).
- **High-Density Utility:** Layouts prioritize spatial efficiency, clear hierarchy, and tight vertical rhythm, mirroring modern development environments.

## Colors

The system uses a strict dark-mode-first monochromatic structure. Color is treated as an active event indicator rather than a stylistic backdrop.

### Foundation & Surfaces
- **Canvas Base (`#0A0A0A`):** The primary view boundary, providing maximum contrast and minimum ocular strain.
- **Panel Surface (`#141414`):** Docked sidebars, tool palettes, inspector panels, and secondary container regions.
- **Elevated Surface (`#1A1A1A`):** Context menus, popovers, modal dialogues, and active split panes.
- **Hairline Borders (`#262626` / `#3F3F46`):** 1px structural dividing lines used across panels, cards, and cell dividers.

### Typography Hierarchy
- **Text Primary (`#FAFAFA`):** Commands, active code, file names, primary values, and dominant data tokens.
- **Text Secondary (`#A1A1AA`):** Standard descriptions, table cell records, inactive breadcrumbs, and input placeholders.
- **Text Muted (`#71717A`):** Timestamps, metadata keys, keyboard shortcut legends, and inactive line numbers.

### Chromatic Signal
- **Signal Active (`#22C55E`):** A single emerald accent strictly designated for runtime health, live git states, passing tests, and confirmed telemetry. It must never be applied as a full button background, ambient glow, or decorative banner.

## Typography

Inter governs the operational canvas, optimized for high legibility at micro scales and rapid reading under dense layout conditions.

### Typesetting Rules
- **Eyebrow Headers (`label-eyebrow`):** Rendered in uppercase with tracking set to `0.08em` for panel captions, categorization tags, and metadata titles.
- **Data & Tables:** Body copy scales default to `body-md` (13px) to maximize viewable data capacity within split panels.
- **Numbers & Metrics:** Tabular figures (`font-variant-numeric: tabular-nums`) must be enforced for all table cells, run durations, timestamps, and key-value arrays to maintain alignment across state changes.

## Layout & Spacing

Layout geometry follows an engineering workbench model: a viewport-bound application frame structured into panels, code viewports, and inspector sidebars rather than standard continuous web pages.

### Structural Strategy
- **Application Shell:** Strict edge-to-edge frame locking with zero outer body scroll. Sub-sections scroll internally inside bounded containers (`overflow-y: auto`).
- **Dividers Over White Space:** Regions are defined and compartmentalized using `1px solid #262626` borders rather than wide ambient margins.
- **Compact Spacing Scale:** Padding inside toolbars, tab strips, and tree nodes uses `space-xs` (4px) and `space-sm` (8px). General section margins stick firmly to `space-md` (12px) to `space-xl` (24px).

### Responsive Adaptation
- **Desktop (1024px+):** Tri-panel architecture (primary explorer 240px fixed, main buffer fluid, inspector 280px collapsable).
- **Tablet (768px - 1023px):** Secondary inspector collapses into a drawer; primary explorer transitions to an off-canvas slide-out or icon ribbon.
- **Mobile (<768px):** Single-pane layout with stacked view ports. Fixed toolbars transition into sticky bottom drawers or modal search sheets.

## Elevation & Depth

Visual depth avoids diffused ambient drop shadows entirely. The interface relies on flat architectural planes delineated by tonal separation and razor-sharp borderlines.

### Layering Strategy
1. **Tier 0 (Root Canvas):** `#0A0A0A` — The base window substrate.
2. **Tier 1 (Panels & Toolbars):** `#141414` — Positioned directly over the canvas, bounded by a 1px border of `#262626`.
3. **Tier 2 (Cards, Editors, Lists):** `#141414` to `#1A1A1A` — Distinct modules with clear boundary definitions (`1px solid #262626`).
4. **Tier 3 (Floating Menus, Command Palettes):** `#1A1A1A` — Elevated above all workspaces with a high-contrast hairline border (`#3F3F46`) and a directional contact shadow: `0 4px 16px rgba(0, 0, 0, 0.6)`.

No soft glow effects, blurred backdrops, or color-tinted drop shadows are permitted.

## Shapes

The geometric framework is defined by sharp precision, utilizing micro-radii that prevent visual clutter while softening abrupt pixel corners.

- **Standard UI Elements (`roundedness: 1`):** Buttons, inputs, chips, tree rows, and badges use `0.25rem` (4px).
- **Panels & Overlays (`rounded-lg`):** Modals, code containers, and flyouts use `0.5rem` (8px).
- **Full Bleed Elements:** Tab boundaries, split-view dividers, and workbench headers use `0px` radius to snap seamlessly against adjacent container walls.

## Components

### Buttons
- **Primary Action:** Background `#FAFAFA`, text `#0A0A0A`, font-weight `500`, border-radius `4px`. Hover state shifts to `#E4E4E7`.
- **Secondary / Utility:** Background `transparent`, text `#FAFAFA`, border `1px solid #262626`. Hover state shifts background to `#1A1A1A` and border to `#3F3F46`.
- **Destructive:** Border `1px solid #7F1D1D`, text `#F87171`, background `transparent`. Hover shifts background to `rgba(127, 29, 29, 0.15)`.

### Chips & Badges
- **Status Indicator:** Transparent or `#141414` background with `1px solid #262626` outline. Contains a dedicated 6px circular dot (`#22C55E` when active, `#71717A` when standby).
- **Metadata Tag:** Background `#18181B`, border `1px solid #27272A`, text `#A1A1AA`, padding `2px 6px`, font size `11px`, letter-spacing `0.05em`.

### Lists & Tree Views
- **Tree Node Rows:** Height `28px`, padding `0 8px`, border-radius `3px`.
- **Selection State:** Active item receives `#1E1E1E` background with a left inset indicator `2px solid #FAFAFA`. Inactive hover receives `#171717`.

### Checkboxes & Radios
- **Structure:** 14px × 14px box, `1px solid #3F3F46`, background `#0A0A0A`, border-radius `2px`.
- **Checked State:** Background `#FAFAFA`, indicator `#0A0A0A` (or status emerald `#22C55E` in live validation modes).

### Input Fields & Search Bars
- **Frame:** Background `#0F0F0F`, border `1px solid #262626`, text `#FAFAFA`, height `32px`, padding `0 10px`, font-size `13px`.
- **Focus State:** Border color shifts cleanly to `#52525B`. Box-shadows and rings are omitted in favor of sharp border contrast.

### Cards & Panels
- **Structure:** Background `#141414`, border `1px solid #262626`, border-radius `4px`, padding `16px`.
- **Card Header:** Subdivided by a `1px solid #1E1E1E` hairline separator, housing uppercase eyebrow text (`#71717A`).

### Command Palette (Modal)
- Centered overlay, width `640px`, background `#141414`, border `1px solid #3F3F46`, shadow `0 16px 32px rgba(0, 0, 0, 0.8)`. Contains an integrated 44px borderless query input.