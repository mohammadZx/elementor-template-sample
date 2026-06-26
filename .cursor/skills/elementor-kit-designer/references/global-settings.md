# Global Settings Reference

## Envato: `templates/global.json`

```json
{
  "version": "0.4",
  "title": "Global Kit Styles",
  "type": "section",
  "metadata": {
    "template_type": "global-styles",
    "include_in_zip": "1"
  },
  "content": [],
  "page_settings": { /* all globals here */ }
}
```

## Pro Export: `site-settings.json`

```json
{
  "content": [],
  "settings": { /* all globals here */ },
  "theme": { "name": "Hello Elementor", "slug": "hello-elementor", "version": "3.4.4" },
  "experiments": { /* elementor feature flags */ }
}
```

---

## Color Tokens

### System colors (required IDs)

| `_id` | Typical role |
|-------|--------------|
| `primary` | Brand / headings accent |
| `secondary` | Dark bg or contrast |
| `text` | Body text |
| `accent` | Light text / highlights |

```json
{
  "_id": "primary",
  "title": "Primary",
  "color": "#FFB800"
}
```

### Custom colors

Generate 7-char alphanumeric `_id` (Elementor auto-format). Use semantic titles.

Common patterns from samples:
- `b52a43e` — Border (`#FFFFFF1A` with alpha)
- `6210805` — Transparent (`#00000000`)
- `9b0476e` — BG Dark
- `c0db980` — BG Card (with alpha)
- `d49ac81` — Button color
- `87cf6c1` — Off White background

---

## Typography Tokens

### Structure

```json
{
  "_id": "primary",
  "title": "H1",
  "typography_typography": "custom",
  "typography_font_family": "Outfit",
  "typography_font_weight": "700",
  "typography_font_size": { "unit": "px", "size": "80", "sizes": [] },
  "typography_font_size_tablet": { "unit": "px", "size": "65", "sizes": [] },
  "typography_font_size_mobile": { "unit": "px", "size": "45", "sizes": [] },
  "typography_line_height": { "unit": "em", "size": "1.1", "sizes": [] },
  "typography_line_height_tablet": { "unit": "em", "size": "1.1", "sizes": [] },
  "typography_line_height_mobile": { "unit": "em", "size": "1.1", "sizes": [] },
  "typography_text_transform": "capitalize",
  "typography_letter_spacing": { "unit": "px", "size": "0.5", "sizes": [] }
}
```

### Naming conventions (samples)

| Kit | System typography mapping |
|-----|----------------------------|
| sample-2 | primary=H1, secondary=H2, text=Body, accent=H3 |
| sample-3 | primary=Primary heading, secondary=Secondary, text=Text, accent=Accent |
| sample-1 | primary=Hero Title, secondary=Main Title, text=Body Text, accent=Button |

### Custom typography examples

- `6bfc065` — Button
- `90a692c` — Header Menu
- `326b99f` — Menu (sample-1)
- `a435f28` — Big Hero
- `112b6c4` — Footer

---

## Theme Style Sections

Fields in `page_settings` / `settings`:

### Body

```json
"body_color": "#A0A0A5",
"body_typography_typography": "custom",
"body_typography_font_family": "Inter",
"body_background_background": "classic"
```

### Headings h1–h6

Each has `hN_color`, `hN_typography_typography`, `hN_typography_font_family`, responsive sizes.

### Links

```json
"link_normal_color": "#A0A0A5",
"link_hover_color": "#DB79DE",
"link_normal_typography_typography": "custom"
```

### Buttons

```json
"button_text_color": "#FFFFFF",
"button_background_color": "#51956E",
"button_hover_text_color": "#FFFFFF",
"button_hover_background_color": "#333333",
"button_border_radius": { "unit": "px", "top": "7", "right": "7", "bottom": "7", "left": "7", "isLinked": true },
"button_padding": { "unit": "px", "top": "15", "right": "30", "bottom": "15", "left": "30", "isLinked": false },
"button_border_border": "solid",
"button_box_shadow_box_shadow": { "horizontal": 0, "vertical": 5, "blur": 30, "spread": 0, "color": "rgba(255,255,255,0.1)" }
```

Gradient buttons (sample-3):

```json
"button_background_color_b": "#DB79DE",
"button_background_gradient_angle": { "unit": "deg", "size": 135, "sizes": [] }
```

### Form fields

```json
"form_field_border_border": "solid",
"form_field_border_width": { "unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": true },
"form_field_border_radius": { "unit": "px", "top": "7", "right": "7", "bottom": "7", "left": "7", "isLinked": true },
"form_field_text_color": "#656566",
"form_field_background_color": "#F5F5F7",
"form_field_focus_border_color": "#51956E"
```

### Images

```json
"image_border_radius": { "unit": "px", "top": "15", "right": "15", "bottom": "15", "left": "15", "isLinked": true }
```

---

## `__globals__` Binding (global file)

Full example from sample-2:

```json
"__globals__": {
  "button_typography_typography": "globals/typography?id=6bfc065",
  "button_text_color": "globals/colors?id=primary",
  "button_background_color": "globals/colors?id=secondary",
  "body_typography_typography": "globals/typography?id=text",
  "body_color": "globals/colors?id=text",
  "h1_typography_typography": "globals/typography?id=primary",
  "h1_color": "globals/colors?id=primary",
  "form_field_border_color": "globals/colors?id=b52a43e",
  "body_background_color": "globals/colors?id=secondary"
}
```

**Rule:** When creating new kits, define tokens first, then bind theme styles via `__globals__`. Templates should also reference the same tokens.

---

## Layout & Viewport

```json
"container_width": { "unit": "px", "size": 1280, "sizes": [] },
"viewport_md": 768,
"viewport_lg": 1025,
"page_title_selector": "h1.entry-title",
"space_between_widgets": { "column": "20", "row": "20", "isLinked": true, "unit": "px", "size": 14 },
"default_generic_fonts": "Sans-serif"
```

---

## Custom Fonts (`custom-fonts.json`)

Pro export only. Array format:

```json
[
  {
    "ID": 12,
    "post_title": "iranyekan",
    "post_status": "publish",
    "font_type": { "iranyekan": "custom" },
    "font_files": [
      {
        "font_weight": "normal",
        "font_style": "normal",
        "woff": { "url": "https://example.com/font.woff" },
        "woff2": { "url": "https://example.com/font.woff2" },
        "ttf": { "url": "https://example.com/font.ttf" }
      }
    ],
    "font_face": "@font-face {\n\tfont-family: 'iranyekan';\n\t..."
  }
]
```

Reference `typography_font_family: "iranyekan"` in globals after defining custom fonts.
