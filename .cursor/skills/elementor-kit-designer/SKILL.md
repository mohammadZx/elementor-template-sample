---
name: elementor-kit-designer
description: Design and generate Elementor Template Kit JSON files (manifest, global styles, page/header/footer templates) with responsive layout, RTL/Persian support, global color/typography tokens, and custom HTML/CSS/JS. Use when creating or editing Elementor kits, templates/*.json, site-settings.json, global.json, or manifest.json in this repository.
paths: "**/*.json,**/manifest.json,**/site-settings.json,**/custom-fonts.json,**/templates/**"
---

# Elementor Kit Designer

Design production-ready Elementor Template Kits as valid JSON matching the patterns in `sample-1/`, `sample-2/`, and `sample-3/`.

## When to Use

- Creating a new kit (manifest + global styles + templates)
- Adding or editing page, header, footer, archive, single-post, or 404 templates
- Defining global colors, typography, buttons, forms, layout defaults
- Building responsive sections with tablet/mobile overrides
- RTL/Persian/Arabic layouts with correct alignment and fonts
- Embedding custom HTML, CSS, or JS (widgets, site settings, or libraries)

## Workflow

1. **Clarify kit format** — Envato TK (`manifest_version`) vs Elementor Pro export (`elementor_version` in manifest). See [references/kit-formats.md](references/kit-formats.md).
2. **Define globals first** — `templates/global.json` (Envato) or `site-settings.json` (Pro export). See [references/global-settings.md](references/global-settings.md).
3. **Register templates in manifest** — map every JSON file with correct `type`, `doc_type`, conditions, and plugins.
4. **Build template JSON** — nested `container` → `widget` tree. See [references/template-structure.md](references/template-structure.md).
5. **Apply globals via `__globals__`** — never hardcode colors/fonts when a global exists.
6. **Add responsive + language rules** — `_tablet`, `_mobile`, `hide_*`, RTL alignment. See [references/responsive-rtl.md](references/responsive-rtl.md).
7. **Validate JSON** — unique 8-char hex `id` per element, valid `widgetType`, required metadata fields.

## Kit Format Decision

| Signal in repo | Format | Global file | Manifest |
|----------------|--------|-------------|----------|
| `manifest_version: "1.0.23"` | Envato Template Kit | `templates/global.json` | `templates[]` array with `source` paths |
| `elementor_version` + numeric template keys | Elementor Pro Kit Export | `site-settings.json` | `templates: { "59": {...} }` object |

**Default for new kits in this repo:** Envato format (`sample-2` / `sample-3` style) unless the user explicitly needs full Pro export with `content/page/`, `wp-content/`, and taxonomies.

## Global Settings Rules

### Colors

- **System colors** (fixed `_id`): `primary`, `secondary`, `text`, `accent`
- **Custom colors**: random 7-char hex `_id` (e.g. `b52a43e`) + descriptive `title`
- Reference globals as: `"globals/colors?id=primary"` or `"globals/colors?id=b52a43e"`

### Typography

- **System typography** `_id`: `primary`, `secondary`, `text`, `accent`
- **Custom typography**: 7-char `_id` + `title` (e.g. `69ad638` = H4)
- Always set `typography_typography: "custom"` and include responsive sizes:
  - `typography_font_size` + `typography_font_size_tablet` + `typography_font_size_mobile`
  - Same pattern for `line_height`, `letter_spacing`

### Theme style bindings (`__globals__` in global file)

Map body, headings h1–h6, links, buttons, forms to globals:

```json
"__globals__": {
  "body_typography_typography": "globals/typography?id=text",
  "body_color": "globals/colors?id=text",
  "h1_typography_typography": "globals/typography?id=primary",
  "button_background_color": "globals/colors?id=d49ac81",
  "button_typography_typography": "globals/typography?id=6bfc065"
}
```

### Layout defaults

```json
"container_width": { "unit": "px", "size": 1280, "sizes": [] },
"viewport_md": 768,
"viewport_lg": 1025,
"space_between_widgets": { "column": "20", "row": "20", "isLinked": true, "unit": "px" }
```

### Site-wide custom CSS (Pro export)

In `site-settings.json` → `settings.custom_css`:

```json
"custom_css": "h1,h2,h3,h4,h5,h6,p{font-feature-settings:'ss01' 1,'salt' 1;}"
```

## Template JSON Structure

### Envato template file (`version: "0.4"`)

```json
{
  "version": "0.4",
  "title": "Home",
  "type": "page",
  "metadata": {
    "template_type": "single-page",
    "include_in_zip": "1",
    "wp_page_template": "elementor_header_footer"
  },
  "content": [ /* container tree */ ],
  "page_settings": []
}
```

### Pro export template (no top-level version)

```json
{
  "content": [ /* container tree */ ],
  "settings": [],
  "metadata": { "envato_tk_source_kit": "16" }
}
```

### Element node anatomy

Every node requires: `id`, `settings`, `elements`, `elType`, and for widgets `widgetType` + `isInner: false`.

```json
{
  "id": "a1b2c3d4",
  "settings": {
    "flex_direction": "column",
    "padding": { "unit": "px", "top": "100", "right": "0", "bottom": "100", "left": "0", "isLinked": false },
    "padding_tablet": { "unit": "px", "top": "70", "right": "20", "bottom": "70", "left": "20", "isLinked": false },
    "__globals__": { "background_color": "globals/colors?id=secondary" }
  },
  "elements": [],
  "isInner": false,
  "elType": "container"
}
```

**ID generation:** 8 lowercase hex chars (e.g. `429bd3a1`). Must be unique within the file.

**Containers:** `elType: "container"`. Use `flex_direction`, `flex_justify_content`, `flex_align_items`, `flex_gap`, `content_width` (`full` or boxed), `width` with `%` or `px`.

**Inner containers:** `isInner: true` on nested containers.

## Using Global Tokens in Templates

Prefer `__globals__` over raw hex values:

```json
"__globals__": {
  "title_color": "globals/colors?id=primary",
  "typography_typography": "globals/typography?id=secondary",
  "background_color": "globals/colors?id=9b0476e"
}
```

Widget-specific global keys (common):

| Widget | Global keys |
|--------|-------------|
| `heading` | `title_color`, `typography_typography` |
| `text-editor` | `text_color`, `typography_typography` |
| `button` | `button_text_color`, `background_color`, `button_background_hover_color`, `typography_typography` |
| `icon-box` | `title_color`, `description_color`, `primary_color` |
| `nav-menu` | `color_menu_item`, `color_menu_item_hover`, `menu_typography_typography` |

## Core Widgets (native Elementor)

Use these unless the kit's `required_plugins` / `plugins` list includes third-party widgets.

| widgetType | Key settings |
|------------|--------------|
| `heading` | `title`, `header_size` (h1–h6), `align`, `align_mobile` |
| `text-editor` | `editor` (HTML string) |
| `button` | `text`, `link` (url/is_external/nofollow), `selected_icon`, `icon_align` |
| `image` | `image` ({url, id, size, alt, source}), `image_size`, `link_to`, `align` |
| `icon-box` | `selected_icon`, `title_text`, `description_text`, `position` |
| `icon-list` | `icon_list` (array of {text, selected_icon, link}) |
| `divider` | `style`, `weight`, `gap` |
| `spacer` | `space` ({unit, size}) |
| `nav-menu` | `menu`, `menu_name`, `align_items`, `pointer`, toggle icons |
| `form` | Elementor Pro form fields (use when Pro required) |
| `posts` / `archive-posts` | Theme Builder loops |
| `html` | `html` — raw HTML/CSS/JS block |

Full catalog: [references/widgets-catalog.md](references/widgets-catalog.md)

## Third-Party Widgets (match manifest plugins)

Only use if listed in `required_plugins` / `plugins`:

| Plugin | widgetType examples |
|--------|---------------------|
| Jeg Kit (`jeg-elementor-kit`) | `jkit_heading`, `jkit_button`, `jkit_accordion`, `jkit_icon_box`, `jkit_post_block` |
| ElementsKit Lite | `elementskit-accordion`, `elementskit-header-search`, `elementskit-blog-posts`, `elementskit-testimonial` |
| MetForm | `metform`, `mf-text`, `mf-textarea`, `mf-button`, `mf-telephone` |
| Skyboot Custom Icons | Icon libraries: `skb_cife-themify-icon`, `ekiticons`, `fa-solid` |

**jkit_heading** pattern (from `sample-2`):

```json
{
  "widgetType": "jkit_heading",
  "settings": {
    "sg_title_text": "Powering the {{Future}} of Construction.",
    "sg_title_html_tag": "h1",
    "sg_subtitle_heading": "Subtitle text",
    "__globals__": {
      "st_title_color_responsive": "globals/colors?id=accent",
      "st_title_typography_content_typography_typography": "globals/typography?id=primary"
    },
    "st_general_alignment_responsive_mobile": "center"
  }
}
```

## Dynamic Tags (`__dynamic__`)

For Theme Builder and dynamic content:

```json
"__dynamic__": {
  "link": "[elementor-tag id=\"5caaef3\" name=\"site-url\" settings=\"%7B%7D\"]",
  "title": "[elementor-tag id=\"abc1234\" name=\"post-title\" settings=\"%7B%7D\"]",
  "background_image": "[elementor-tag id=\"0906bec\" name=\"post-featured-image\" settings=\"%7B%7D\"]"
}
```

Common tag names: `site-url`, `internal-url`, `post-title`, `post-excerpt`, `post-featured-image`, `page-title`, `author-name`.

## Template Types & Conditions

| type | metadata.template_type | Pro conditions |
|------|------------------------|----------------|
| Page | `single-page` | — |
| Header | `section-header` | `include/general` |
| Footer | `section-footer` | `include/general` |
| Global styles | `global-styles` | — |
| Single post | `single-post` | `include/singular/post` |
| Archive | `single-404` or archive type | `include/archive` |
| 404 | `single-404` | `include/singular/not_found404` |

Envato manifest `type` values: `page`, `section`, `header`, `footer`, `archive`, `single-post`, `error-404`.

Pro export `doc_type`: `page`, `header`, `footer`, `archive`, `single-post`, `error-404`.

## Responsive Design

Breakpoints (from globals): **mobile** ≤767px, **tablet** 768–1024px, **desktop** ≥1025px.

### Suffix convention

| Desktop key | Tablet | Mobile |
|-------------|--------|--------|
| `padding` | `padding_tablet` | `padding_mobile` |
| `margin` | `margin_tablet` | `margin_mobile` |
| `width` | `width_tablet` | `width_mobile` |
| `typography_font_size` | `typography_font_size_tablet` | `typography_font_size_mobile` |
| `align` | — | `align_mobile` |
| `hide_desktop` | `hide_tablet` | `hide_mobile` |

Values: `"hidden-tablet"`, `"hidden-mobile"`, `"hidden-desktop"`.

### Responsive checklist

- Hero titles: reduce 30–50% on mobile (e.g. 80px → 45px)
- Section padding: add horizontal `20px` on tablet/mobile
- Column widths: stack to `100%` on mobile (`width_mobile: { "unit": "%", "size": 100 }`)
- Hide non-essential elements on mobile (search, secondary CTAs)
- Menu: `full_width: "stretch"`, toggle icons for mobile

Details: [references/responsive-rtl.md](references/responsive-rtl.md)

## RTL & Persian / Arabic

When user language is Persian (`fa`), Arabic (`ar`), or RTL:

1. **Fonts:** Use Persian web fonts — `iranyekan`, `iransans`, `payda` (see `sample-1/custom-fonts.json` + `site-settings.json`)
2. **Alignment:** `align: "right"` for headings/images; `flex_justify_content: "flex-end"` where appropriate
3. **Icons:** Use RTL-friendly icons (e.g. `ti-arrow-top-left` instead of arrow-right for "contact" CTAs in RTL)
4. **Padding:** Swap logical sides — more `padding` on `right` for desktop nav offset
5. **Typography:** Avoid `text-transform: uppercase` on Persian body text; use for labels/buttons only
6. **Custom CSS:** Enable Persian ligatures:
   ```css
   h1,h2,h3,h4,h5,h6,p{font-feature-settings:'ss01' 1,'salt' 1;font-variant-ligatures:discretionary-ligatures;}
   ```
7. **Nav menu:** `toggle_align: "left"` (hamburger on left in RTL)
8. **Content:** User-facing strings in target language (Persian in `sample-1`)

### custom-fonts.json (Pro export)

Array of font entries with `post_title`, `font_files` (woff/woff2/ttf), and `font_face` CSS string.

## Custom HTML, CSS & JavaScript

### 1. HTML widget (`widgetType: "html"`)

```json
{
  "id": "c0de0001",
  "settings": {
    "html": "<div class=\"my-widget\">\n  <style>.my-widget{color:var(--e-global-color-primary);}</style>\n  <script src=\"https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.js\"></script>\n  <script>/* init */</script>\n</div>"
  },
  "elements": [],
  "isInner": false,
  "widgetType": "html",
  "elType": "widget"
}
```

### 2. Element custom CSS (`_element_custom_css`)

On any element's `settings`:

```json
"_element_custom_css": "selector .elementor-widget-container { backdrop-filter: blur(10px); }"
```

### 3. Site / kit global CSS

- Envato: `page_settings.custom_css` in `global.json`
- Pro export: `settings.custom_css` in `site-settings.json`

### 4. External libraries

Load via HTML widget or enqueue in custom CSS `@import`:

- Swiper, AOS, GSAP, Lottie — `<script src="...">` + init in `<script>` block
- Prefer CDN URLs; note dependency order (CSS before JS)

**Security:** No inline user input; escape JSON strings (`<\/script>` in JS inside JSON).

Details: [references/custom-code.md](references/custom-code.md)

## Manifest Checklist

### Envato (`sample-2`, `sample-3`)

```json
{
  "manifest_version": "1.0.23",
  "title": "Kit Name",
  "page_builder": "elementor",
  "kit_version": "1.0.0",
  "templates": [ /* name, source, type, category, metadata */ ],
  "required_plugins": [ /* name, version, file, author */ ],
  "images": [ /* filename, templates[], dimensions */ ]
}
```

- First template should be `Global Kit Styles` → `templates/global.json`
- Set `elementor_pro_required: true` when using `nav-menu` Pro, `form`, header/footer types, or Pro conditions

### Elementor Pro export (`sample-1`)

```json
{
  "name": "kit-slug",
  "title": "Kit Title",
  "elementor_version": "3.31.2",
  "site-settings": ["global-colors", "global-typography", "theme-style-typography", ...],
  "plugins": [ /* name, plugin path, version */ ],
  "templates": { "59": { "title": "Home", "doc_type": "page" } },
  "content": { "page": { "200": { "title": "...", "doc_type": "wp-page" } } }
}
```

## Page Section Patterns (from samples)

### Hero with background overlay (`sample-1` pages)

```json
{
  "flex_direction": "column",
  "background_background": "classic",
  "background_image": { "id": 30, "url": "...", "source": "library" },
  "background_size": "cover",
  "background_overlay_background": "classic",
  "background_overlay_opacity": { "unit": "px", "size": 0.8 },
  "margin": { "top": "-130" },
  "padding": { "top": "130" },
  "padding_tablet": { "top": "0", "left": "20", "right": "20" },
  "__globals__": { "background_overlay_color": "globals/colors?id=text" }
}
```

### Header layout (3-column flex)

Logo `20%` | Nav `58%` | CTA `22%` — adjust `width_tablet` / `hide_tablet` per `sample-1/templates/23.json`.

### Inner page banner (all inner pages in sample-1)

Reuse hero container settings with shared background image id `30` and `margin-top: -130` to overlap header.

## Quality Checklist

Before delivering JSON:

- [ ] Valid JSON (no trailing commas, escaped `</` in scripts)
- [ ] Unique element `id`s
- [ ] `__globals__` used for colors/typography from global file
- [ ] Tablet + mobile overrides on spacing and typography
- [ ] `manifest.json` lists every template with correct `source` path
- [ ] `required_plugins` includes all third-party widgets used
- [ ] RTL/language rules applied when user specifies Persian/Arabic
- [ ] Images use `{ url, id, source: "library" }` structure
- [ ] Pro-only widgets flagged with `elementor_pro_required`

## Reference Files

| File | Content |
|------|---------|
| [references/kit-formats.md](references/kit-formats.md) | Side-by-side manifest comparison |
| [references/global-settings.md](references/global-settings.md) | Full global.json / site-settings field reference |
| [references/template-structure.md](references/template-structure.md) | Container/widget tree patterns |
| [references/widgets-catalog.md](references/widgets-catalog.md) | All widgetTypes found in repo |
| [references/responsive-rtl.md](references/responsive-rtl.md) | Breakpoints, hide classes, RTL |
| [references/custom-code.md](references/custom-code.md) | HTML/CSS/JS embedding patterns |
| [references/snippets/](references/snippets/) | Copy-paste JSON minimal examples |

## Local Samples

| Kit | Path | Notes |
|-----|------|-------|
| Pro export (Persian/RTL) | `sample-1/` | `site-settings.json`, `custom-fonts.json`, numeric templates |
| Envato (Jeg Kit) | `sample-2/` | `global.json`, `jkit_*` widgets, MetForm |
| Envato (Pro + ElementsKit) | `sample-3/` | Header/footer conditions, `hubnest-*.json` |

When extending an existing kit, **match its format and conventions** — do not mix Envato and Pro export structures in one kit.
