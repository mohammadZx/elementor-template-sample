# Manifest reference (both formats) + taxonomies & WXR

Field-by-field reference for the two `manifest.json` shapes, plus the auxiliary
files in Format A. Covers requirement #7: generate a full kit with settings and
default data.

---

## Format A — Elementor Kit `manifest.json`

```json
{
  "name": "billdins-templatekits",
  "title": "Billdins Template Kit",
  "description": "…",
  "author": "Site Admin",
  "version": "2.0",
  "elementor_version": "3.31.2",
  "created": "2025-10-06 16:31:03",
  "thumbnail": false,
  "site": "https://example.com",
  "site-settings": [
    "global-colors","global-typography","theme-style-typography",
    "theme-style-buttons","theme-style-images","theme-style-form-fields",
    "settings-background","settings-layout","settings-lightbox",
    "settings-page-transitions","settings-custom-css",
    "hello-settings-header","hello-settings-footer"
  ],
  "plugins": [
    {"name":"Elementor","plugin":"elementor/elementor","pluginUri":"…","version":"3.31.2"},
    {"name":"Elementor Pro","plugin":"elementor-pro/elementor-pro","pluginUri":"…","version":"3.31.2"}
  ],
  "templates": {
    "23": {"title":"Header","doc_type":"header","thumbnail":false,"location":"header",
           "conditions":[{"type":"include","name":"general","sub_name":"","sub_id":""}]},
    "59": {"title":"Home","doc_type":"page","thumbnail":false},
    "80": {"title":"Single Post","doc_type":"single-post","thumbnail":false,"location":"single",
           "conditions":[{"type":"include","name":"singular","sub_name":"post","sub_id":""}]},
    "96": {"title":"Blog","doc_type":"archive","thumbnail":false,"location":"archive",
           "conditions":[{"type":"include","name":"archive","sub_name":"","sub_id":""}]}
  },
  "taxonomies": {"post":["category","post_tag"],"nav_menu_item":["nav_menu"]},
  "content": {
    "post": [],
    "page": {
      "200": {"title":"Home","excerpt":"","doc_type":"wp-page","thumbnail":false,
              "url":"https://example.com/","terms":[],"show_on_front":true}
    }
  },
  "wp-content": {
    "post": ["115","122"],
    "page": [],
    "nav_menu_item": ["270","271","272"]
  },
  "custom-post-type-title": {}
}
```

Field notes:
- `site-settings` — which global setting groups are included; mirror what you
  actually put in `site-settings.json`.
- `plugins` — every plugin needed (match the widgets you used; see
  `widgets-reference.md`).
- `templates` — keyed by **post id** (string). `doc_type`: `header`, `footer`,
  `single-post`, `single-page`, `archive`, `error-404`, `page`, `search-results`,
  `popup`. `location` + `conditions` control where theme parts display.
  - condition `type`: `include`|`exclude`; `name`: `general`,`archive`,
    `singular`,`front_page`…; `sub_name`/`sub_id` narrow it (e.g.
    `singular`/`post`).
- `content.page`/`content.post` — actual published Elementor pages/posts, keyed
  by id; file lives at `content/page/{id}.json`.
- `wp-content` — ids whose non-Elementor data is exported as WXR XML under
  `wp-content/{type}/{type}.xml`.

### `site-settings.json`
`{ "content": [], "settings": { …global styles… } }` — the `settings` object is
the global design system (see `global-styles.md`), and may also carry `theme`,
`experiments`, and `metadata` blocks describing the source environment.

### `custom-fonts.json`
Array of font definitions with `@font-face` blocks — see `global-styles.md` §5.

### `taxonomies/*.json`
Plain arrays of term objects:
```json
[{"term_id":11,"name":"Blog","slug":"blog","taxonomy":"category","description":"","parent":0}]
```
`nav_menu.json` holds menus; menu **items** are exported in
`wp-content/nav_menu_item/nav_menu_item.xml`.

### `wp-content/{type}/{type}.xml`
Standard WordPress WXR (eXtended RSS) export for posts/pages/menu-items/CPTs.
Generate with WordPress's exporter; the skill normally produces the JSON parts
and references the WXR, leaving heavy WXR authoring to WordPress itself.

---

## Format B — Envato/WP Template Kit `manifest.json`

```json
{
  "manifest_version": "1.0.23",
  "title": "Rigrent - Heavy Equipment Rental Elementor Template Kit",
  "page_builder": "elementor",
  "kit_version": "1.0.0",
  "templates": [
    {
      "name": "Global Kit Styles",
      "screenshot": "screenshots/global-kit-styles.jpg",
      "source": "templates/global.json",
      "preview_url": "https://example.com",
      "type": "section",
      "category": "page",
      "metadata": {
        "template_type": "global-styles",
        "include_in_zip": "1",
        "elementor_pro_required": null,
        "additional_template_information": ["These are the global theme styles…"]
      },
      "elementor_pro_required": false
    },
    {
      "name": "Home","screenshot":"screenshots/home.jpg","source":"templates/home.json",
      "preview_url":"https://example.com/home/","type":"page","category":"page",
      "metadata":{"template_type":"single-page","include_in_zip":"1","elementor_pro_required":null},
      "elementor_pro_required": false
    }
  ],
  "required_plugins": [
    {"name":"Elementor","version":"3.35.7","file":"elementor/elementor.php","author":"Elementor.com"},
    {"name":"MetForm","version":"4.1.3","file":"metform/metform.php","author":"Wpmet"}
  ],
  "images": [
    {"filename":"hero.jpg","thumbnail_url":"https://…/hero-800x534.jpg",
     "templates":[{"source":"templates/home.json","name":"Home"}],
     "filesize":222219,"dimensions":[1700,1135],
     "image_source":"envato_elements","image_urls":"https://…"}
  ]
}
```

Field notes:
- `manifest_version` — the Template Kit schema version (`1.0.23` in samples).
- `templates[]` — one per JSON file. `type`: `page`|`section`. `category`:
  `page`|`section`. `metadata.template_type`: `global-styles`, `single-page`,
  `single-post`, `single-404`, `section-header`, `section-footer`.
  `screenshot` must point to an existing `screenshots/*.jpg`.
- The **first** template is conventionally `Global Kit Styles` →
  `templates/global.json` with `template_type:"global-styles"` and empty
  `content` + populated `page_settings`.
- `required_plugins[]` — every plugin used by any template (`name`,`version`,
  `file` = main plugin file path, `author`). Always include Elementor; add
  Elementor Pro if any template sets `elementor_pro_required:true`.
- `images[]` — describes demo media (used by the importer to download/import).
  Each entry lists which `templates` use it. Optional but expected for a polished
  kit.

### `templates/{slug}.json`
```json
{"version":"0.4","title":"Home","type":"page",
 "metadata":{"template_type":"single-page","include_in_zip":"1","elementor_pro_required":null,"wp_page_template":"default"},
 "content":[ /* element tree */ ],
 "page_settings":{ /* per-page settings; global.json puts the design system here */ }}
```

### `templates/global.json`
`type:"section"`, `metadata.template_type:"global-styles"`, `content:[]`, and a
full `page_settings` design system (see `global-styles.md`).

### `screenshots/` & `help.html`
- One JPG per template matching `screenshot` paths; the global styles entry uses
  `global-kit-styles.jpg`.
- `help.html` is a small static page redirecting to import help (optional). A
  starter copy is in `assets/templates/help.html`.

---

## Consistency rules (run mentally + via validator)

1. Every `templates[]` `source` (B) / every `templates` id (A) resolves to a
   file that exists.
2. Every plugin needed by a used widget is listed in `plugins`/`required_plugins`.
3. Every `screenshot`/`images.filename` referenced exists (B).
4. Global token ids referenced by `__globals__` exist in the global styles.
5. All JSON parses; all element `id`s are unique within a file.

`scripts/validate_kit.py` checks 1, 4, and 5 automatically and warns on 2–3.
