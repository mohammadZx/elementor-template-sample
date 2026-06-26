# Kit Format Comparison

This repository contains two distinct Elementor kit export formats.

## Format A: Envato Template Kit

**Samples:** `sample-2/`, `sample-3/`

### Directory layout

```
kit-name/
├── manifest.json
├── help.html
├── templates/
│   ├── global.json          ← Global Kit Styles (REQUIRED first import)
│   ├── home.json
│   ├── header.json
│   └── footer.json
└── screenshots/             ← optional, referenced in manifest
```

### manifest.json structure

```json
{
  "manifest_version": "1.0.23",
  "title": "Kit Title",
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
        "elementor_pro_required": null
      },
      "elementor_pro_required": false
    },
    {
      "name": "Home",
      "source": "templates/home.json",
      "type": "page",
      "category": "page",
      "metadata": {
        "template_type": "single-page",
        "include_in_zip": "1",
        "wp_page_template": "elementor_header_footer"
      }
    }
  ],
  "required_plugins": [
    {
      "name": "Elementor",
      "version": "3.35.7",
      "file": "elementor/elementor.php",
      "author": "Elementor.com"
    }
  ],
  "images": [
    {
      "filename": "hero.jpg",
      "thumbnail_url": "https://...",
      "templates": [{ "source": "templates/home.json", "name": "Home" }],
      "filesize": 222219,
      "dimensions": [1700, 1135],
      "image_source": "envato_elements"
    }
  ]
}
```

### Template file structure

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
  "content": [],
  "page_settings": []
}
```

### Global styles location

`templates/global.json` with `type: "section"` and `metadata.template_type: "global-styles"`.
Settings live in `page_settings` (not `settings`).

---

## Format B: Elementor Pro Kit Export

**Sample:** `sample-1/`

### Directory layout

```
kit-name/
├── manifest.json
├── site-settings.json       ← Global colors, typography, theme styles
├── custom-fonts.json        ← Custom @font-face definitions
├── templates/
│   ├── 23.json              ← Numeric IDs as filenames
│   └── 59.json
├── content/
│   └── page/
│       └── 200.json         ← WordPress page content
├── taxonomies/
│   ├── category.json
│   ├── post_tag.json
│   └── nav_menu.json
└── wp-content/              ← XML exports for posts, menus, etc.
```

### manifest.json structure

```json
{
  "name": "billdins-templatekits",
  "title": "billdins templatekits",
  "elementor_version": "3.31.2",
  "version": "2.0",
  "site-settings": [
    "global-colors",
    "global-typography",
    "theme-style-typography",
    "theme-style-buttons",
    "theme-style-images",
    "theme-style-form-fields",
    "settings-background",
    "settings-layout",
    "settings-custom-css"
  ],
  "plugins": [
    {
      "name": "Elementor Pro",
      "plugin": "elementor-pro/elementor-pro",
      "version": "3.31.2"
    }
  ],
  "templates": {
    "59": {
      "title": "Home",
      "doc_type": "page",
      "thumbnail": false
    },
    "23": {
      "title": "Header",
      "doc_type": "header",
      "location": "header",
      "conditions": [
        { "type": "include", "name": "general", "sub_name": "", "sub_id": "" }
      ]
    }
  },
  "content": {
    "page": {
      "200": {
        "title": "صفحه اصلی",
        "doc_type": "wp-page",
        "show_on_front": true
      }
    }
  }
}
```

### Template file structure

No `version` field at root:

```json
{
  "content": [],
  "settings": [],
  "metadata": {}
}
```

### Global styles location

`site-settings.json`:

```json
{
  "content": [],
  "settings": {
    "system_colors": [],
    "custom_colors": [],
    "system_typography": [],
    "custom_typography": [],
    "container_width": { "unit": "px", "size": 1280 },
    "custom_css": "..."
  },
  "theme": { "name": "Hello Elementor", "slug": "hello-elementor" }
}
```

---

## Choosing a Format

| Need | Use |
|------|-----|
| Envato / Template Kit market upload | Format A |
| Elementor → Tools → Import/Export Kit | Format B |
| Theme Builder conditions in manifest | Either (A uses metadata, B uses conditions array) |
| Custom fonts file | Format B (`custom-fonts.json`) |
| WordPress pages + menus export | Format B only |
