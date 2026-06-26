# Global styles: colors, typography, theme defaults, fonts

The global styles object defines the kit's design system. Every widget should
reference it instead of hardcoding values. This is requirement #1 and #3 of the
skill: *create* design settings, and *reuse* them when the user provides them.

- **Format A**: lives in `site-settings.json` → top-level `settings` object.
- **Format B**: lives in `templates/global.json` → `page_settings` object.

The field names below are identical for both; only the wrapper differs.

---

## 1. Color system

Four **system colors** are required (ids are fixed slugs). Add any number of
**custom colors** (ids are random 7-hex). Colors support 8-digit hex (RGBA):

```json
"system_colors": [
  {"_id": "primary",   "title": "Primary",   "color": "#FF5E14"},
  {"_id": "secondary", "title": "Secondary", "color": "#FFFFFF"},
  {"_id": "text",      "title": "Text",      "color": "#0E121D"},
  {"_id": "accent",    "title": "Accent",    "color": "#E3E2E2"}
],
"custom_colors": [
  {"_id": "f3ffb31", "title": "Dark Ash",    "color": "#4D5765"},
  {"_id": "2872dad", "title": "Transparent", "color": "#02010100"}
]
```

Reference a color anywhere via `globals/colors?id=<_id>`.

## 2. Typography system

Four **system typography** styles (ids `primary`,`secondary`,`text`,`accent`)
plus any number of **custom typography** entries (random ids). Each entry:

```json
{
  "_id": "primary",
  "title": "Hero Title",
  "typography_typography": "custom",
  "typography_font_family": "iranyekan",
  "typography_font_weight": "700",
  "typography_font_size": {"unit":"px","size":64,"sizes":[]},
  "typography_line_height": {"unit":"em","size":1.2,"sizes":[]},
  "typography_text_transform": "capitalize",
  "typography_letter_spacing": {"unit":"px","size":0.5,"sizes":[]},
  "typography_font_size_tablet": {"unit":"px","size":52,"sizes":[]},
  "typography_font_size_mobile": {"unit":"px","size":42,"sizes":[]},
  "typography_line_height_mobile": {"unit":"em","size":1.2,"sizes":[]}
}
```

Reference via `globals/typography?id=<_id>`. Note the responsive variants
(`_tablet`, `_mobile`) belong **inside** the typography definition.

## 3. Theme style defaults

Beyond the color/typography tokens, the global object sets element defaults
applied site-wide. Common keys:

- Body: `body_typography_*`, `body_color`, `body_background_*`.
- Links: `link_normal_typography_*`, `link_normal_color`.
- Headings: `h1_typography_*` … `h6_typography_*`, `h1_color` … `h6_color`.
- Buttons: `button_typography_*`, `button_text_color`, `button_background_color`,
  `button_hover_text_color`, `button_hover_background_color`,
  `button_border_radius`, `button_padding`.
- Images: `image_border_radius`.
- Form fields: `form_label_*`, `form_field_typography_*`,
  `form_field_text_color`, `form_field_border_*`.
- Layout: `container_width` (A) / `boxed_width` per container, `viewport_md`
  (default 768), `viewport_lg` (default 1025).
- `default_generic_fonts` (e.g. `"Sans-serif"` or a custom family).
- `page_title_selector` (`"h1.entry-title"`), `custom_css` (global CSS string).

### Binding defaults to tokens with `__globals__`

The theme defaults should point at the tokens so changing a token cascades.
Put both a literal fallback and the global pointer:

```json
"button_text_color": "#FFFFFF",
"button_background_color": "#FF5E14",
"__globals__": {
  "button_typography_typography": "globals/typography?id=accent",
  "button_text_color": "globals/colors?id=secondary",
  "button_background_color": "globals/colors?id=primary",
  "h1_typography_typography": "globals/typography?id=primary",
  "h1_color": "globals/colors?id=primary",
  "body_typography_typography": "globals/typography?id=text",
  "body_color": "globals/colors?id=text"
}
```

When the `__globals__` entry is non-empty it **wins** over the literal value;
the literal stays as a fallback for editors that ignore globals.

---

## 4. Using `__globals__` inside widgets

Every widget's `settings` may carry a `__globals__` map so the widget tracks
the kit tokens. Example for a heading:

```json
"settings": {
  "title": "About us",
  "header_size": "h2",
  "__globals__": {
    "typography_typography": "globals/typography?id=secondary",
    "title_color": "globals/colors?id=primary"
  }
}
```

**Rule of thumb**: prefer globals for brand colors and the main type scale; use
literal values only for one-off accents that should not follow the theme.

---

## 5. Custom fonts (Format A — `custom-fonts.json`)

For uploaded/self-hosted fonts (common for Persian/Arabic), each entry has the
font name, the files per weight, and a ready `font_face` CSS block:

```json
[{
  "ID": 12,
  "post_title": "iranyekan",
  "post_status": "publish",
  "font_type": {"iranyekan": "custom"},
  "font_files": [
    {"font_weight":"normal","font_style":"normal",
     "woff2":{"url":"https://example.com/fonts/iranyekan-regular.woff2"},
     "woff":{"url":"https://example.com/fonts/iranyekan-regular.woff"},
     "ttf":{"url":"https://example.com/fonts/iranyekan-regular.ttf"}},
    {"font_weight":"bold","font_style":"normal",
     "woff2":{"url":"https://example.com/fonts/iranyekan-bold.woff2"}}
  ],
  "font_face": "@font-face{font-family:'iranyekan';font-style:normal;font-weight:normal;font-display:auto;src:url('…woff2') format('woff2'),url('…woff') format('woff');}"
}]
```

Then reference the family by name in typography: `"typography_font_family":
"iranyekan"`. For Format B, custom fonts are usually provided by a font plugin
or Google Fonts — set `typography_font_family` to the Google family name (e.g.
`"Outfit"`, `"Inter"`) or instruct the user to register the font.

See `responsive-rtl.md` for choosing Persian/Arabic font families.

---

## 6. Reusing settings the user provides (requirement #3)

When the user supplies an existing global/site-settings file or a kit:

1. **Read its tokens** — note each `_id` and title in `system_colors`,
   `custom_colors`, `system_typography`, `custom_typography`.
2. **Bind, don't duplicate** — in new widgets, set `__globals__` pointers to
   those ids instead of inventing new colors/typography.
3. **Match the type scale** — reuse the existing `h1..h6`/button typography ids
   for headings and buttons so the new content is visually consistent.
4. **Respect existing breakpoints** — read `viewport_md`/`viewport_lg` and any
   custom breakpoints; author responsive overrides to match them.
5. Only add new tokens when the brief truly needs a color/style not present,
   and give it a descriptive `title` + a fresh random `_id`.

Use `scripts/build_global_styles.py` to author a fresh global file from a brand
spec, or as a template to extend an existing one.
