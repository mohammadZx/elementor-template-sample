# Responsive Design & RTL Reference

## Breakpoints

Defined in global settings:

```json
"viewport_md": 768,
"viewport_lg": 1025
```

| Device | Width | Setting suffix |
|--------|-------|----------------|
| Desktop | ≥1025px | (no suffix — base key) |
| Tablet | 768–1024px | `_tablet` |
| Mobile | ≤767px | `_mobile` |

## Responsive Property Suffixes

Apply to containers and widgets:

### Spacing

- `padding` → `padding_tablet` → `padding_mobile`
- `margin` → `margin_tablet` → `margin_mobile`

### Sizing

- `width` → `width_tablet` → `width_mobile`
- `min_height` → `min_height_tablet` → `min_height_mobile`
- `boxed_width` — usually desktop only

### Typography (in globals)

- `typography_font_size` → `typography_font_size_tablet` → `typography_font_size_mobile`
- `typography_line_height` → `typography_line_height_tablet` → `typography_line_height_mobile`
- `typography_letter_spacing` → `typography_letter_spacing_tablet` → `typography_letter_spacing_mobile`

### Alignment

- `align` (desktop) + `align_mobile` (no tablet-specific in most samples)
- `st_general_alignment_responsive_mobile` (Jeg Kit headings)

### Background

- `background_color_stop_tablet`, `background_gradient_angle_tablet`

### Position offsets

- `_offset_x` → `_offset_x_tablet` → `_offset_x_mobile`

## Visibility Controls

```json
"hide_tablet": "hidden-tablet",
"hide_mobile": "hidden-mobile",
"hide_desktop": "hidden-desktop"
```

**Pattern from sample-1 header:** Hide search + CTA on tablet/mobile:

```json
"hide_tablet": "hidden-tablet",
"hide_mobile": "hidden-mobile"
```

## Responsive Typography Scale (reference)

From sample-2 global.json:

| Style | Desktop | Tablet | Mobile |
|-------|---------|--------|--------|
| H1 | 80px | 65px | 45px |
| H2 | 55px | 50px | 38px |
| H3 | 40px | 26px | 25px |
| H4 | 30px | 25px | 22px |
| Body | 16px | 16px | 16px |

From sample-3 global.json:

| Style | Desktop | Tablet | Mobile |
|-------|---------|--------|--------|
| Primary | 48px | 37px | 30px |
| Secondary | 39px | 31px | 24px |
| Text | 16px | 15px | 14px |

From sample-1 (Persian):

| Style | Desktop | Mobile |
|-------|---------|--------|
| Hero Title | 64px | 42px |
| Main Title | 48px | 30px |

## Layout Responsive Patterns

### Stack columns on mobile

```json
"width": { "unit": "%", "size": 50 },
"width_tablet": { "unit": "%", "size": 50 },
"width_mobile": { "unit": "%", "size": 100 }
```

### Header: logo + menu split

```json
// Logo container
"width": { "unit": "%", "size": 20 },
"width_tablet": { "unit": "%", "size": 50 },
"width_mobile": { "unit": "%", "size": 45 }

// Nav container
"width": { "unit": "%", "size": 58 },
"width_tablet": { "unit": "%", "size": 50 },
"width_mobile": { "unit": "%", "size": 45 }
```

### Section horizontal padding

```json
"padding": { "top": "100", "right": "0", "bottom": "100", "left": "0" },
"padding_tablet": { "top": "70", "right": "20", "bottom": "70", "left": "20", "isLinked": false }
```

### Hero overlap with fixed header

```json
"margin": { "top": "-130" },
"padding": { "top": "130" },
"margin_tablet": { "top": "0" },
"padding_tablet": { "top": "0", "left": "20", "right": "20" }
```

## RTL (Right-to-Left) Design

### When to apply

User language is Persian (`fa`), Arabic (`ar`), Hebrew (`he`), or explicitly requests RTL.

### Font stack (Persian samples)

| Font family | Usage |
|-------------|-------|
| `iranyekan` | Primary body + headings |
| `payda` | h1 accent (sample-1) |
| `iransans` | Search inputs |

### Alignment rules

| Element | LTR | RTL |
|---------|-----|-----|
| Logo | `align: "left"` | `align: "right"` |
| Heading | `align: "left"` | `align: "right"` |
| Hero content | `flex_justify_content: "flex-start"` | `flex_justify_content: "flex-end"` |
| Button icon | `icon_align: "right"` | `icon_align: "left"` |
| Menu toggle | `toggle_align: "right"` | `toggle_align: "left"` |

### Padding / margin mirroring

In RTL, increase `padding` on the `right` side where LTR kits use `left`:

```json
"padding": { "top": "0", "left": "10", "bottom": "0", "right": "0" }
```

### Typography cautions

- Do **not** apply `text-transform: uppercase` to Persian/Arabic body text
- Use `font-feature-settings` for Persian ligatures (see custom CSS)
- `typography_text_transform: "capitalize"` on headings — use sparingly for Persian

### Icon direction

Use directionally correct icons:
- LTR CTA: `fas fa-arrow-right`
- RTL CTA: `ti-arrow-top-left` or `fas fa-arrow-left`

### Content language

Write all user-visible strings in the target language. Sample-1 uses Persian throughout (`تماس با ما`, `صفحه اصلی`, etc.).

### WordPress considerations (inform user)

RTL also requires:
- WordPress locale / RTL stylesheet
- `dir="rtl"` on `<html>` (theme or plugin)
- Elementor → Site Settings → Layout → RTL if available

The JSON kit should mirror RTL in alignments even before WP RTL is enabled.

## Flex direction for RTL sections

For mixed icon+text rows in RTL:

```json
"flex_direction": "row",
"flex_direction_mobile": "column"
```

Consider visual order: in RTL flex rows, first child appears on the right.

## Testing checklist

- [ ] All sections readable at 375px width
- [ ] No horizontal overflow (widths sum ≤100%)
- [ ] Touch targets ≥44px on mobile (button padding)
- [ ] Menu toggle visible on mobile
- [ ] Typography scales down on mobile
- [ ] RTL: text aligns right, icons mirror correctly
- [ ] Persian: fonts load from `custom-fonts.json`
