# Kit formats: A (Elementor Kit export) vs B (Envato Template Kit)

There are two on-disk shapes for Elementor content. Pick one and stay
consistent across every file you generate.

---

## Format A — Elementor Kit export (full WordPress import)

A complete site export produced by Elementor's Import/Export Kit. Used when the
user wants a full site with pages, posts, menus, theme styles and fonts.

### Folder layout

```
kit/
├── manifest.json              # index of everything in the kit
├── site-settings.json         # GLOBAL design (colors, typography, theme style)
├── custom-fonts.json          # @font-face definitions for custom/uploaded fonts
├── templates/
│   └── {post_id}.json         # theme-builder parts: header, footer, single, archive, page templates
├── content/
│   ├── page/{id}.json         # actual published pages (Elementor data)
│   └── post/{id}.json         # actual posts
├── taxonomies/
│   ├── category.json
│   ├── post_tag.json
│   └── nav_menu.json          # menus
└── wp-content/
    ├── page/page.xml          # WordPress WXR export for non-Elementor data
    ├── post/post.xml
    ├── nav_menu_item/nav_menu_item.xml
    └── ...                    # one folder per post type
```

### Key traits

- `manifest.json` keys: `name`, `title`, `description`, `author`, `version`,
  `elementor_version`, `site-settings` (array of enabled setting groups),
  `plugins` (required plugins w/ versions), `templates` (object keyed by post
  id), `taxonomies`, `content`, `wp-content`, `custom-post-type-title`.
- Templates are keyed by **numeric post id**, each with `title`, `doc_type`
  (`header`,`footer`,`single-post`,`archive`,`error-404`,`page`…), `location`,
  and display `conditions`.
- Global design lives in **`site-settings.json`** under a top-level `settings`
  object (see `global-styles.md`).
- Each `templates/{id}.json` and `content/page/{id}.json` has
  `{ "content": [...], "settings": {...}, "metadata": {...} }`.

Use Format A when the deliverable is "import this and my whole site is ready."

---

## Format B — Envato / WP Template Kit (distributable design kit)

A design kit imported via the "Template Kit Import" plugin. Each template is a
standalone JSON file referenced from the manifest.

### Folder layout

```
kit/
├── manifest.json              # kit metadata + template list + assets
├── help.html                  # static redirect to import help (optional)
├── templates/
│   ├── global.json            # GLOBAL design (page_settings) — template_type "global-styles"
│   ├── header.json            # template_type "section-header"
│   ├── footer.json            # template_type "section-footer"
│   ├── home.json              # template_type "single-page"
│   └── ...                    # one file per page/section
└── screenshots/
    └── {slug}.jpg             # one preview per template (matches manifest)
```

### Key traits

- `manifest.json` keys: `manifest_version` (e.g. `1.0.23`), `title`,
  `page_builder` (`"elementor"`), `kit_version`, `templates` (array),
  `required_plugins` (array), `images` (array describing demo images).
- Each `templates[]` entry: `name`, `screenshot`, `source`
  (`templates/x.json`), `preview_url`, `type` (`page`|`section`), `category`,
  `metadata.template_type`, `elementor_pro_required`.
- `template_type` values seen: `global-styles`, `single-page`, `single-post`,
  `single-404`, `section-header`, `section-footer`.
- Global design lives in **`templates/global.json`** under `page_settings`
  (same field names as Format A's `settings`).
- Each template file: `{ "version":"0.4", "title":"…", "type":"page|section",
  "metadata":{…}, "content":[…], "page_settings":{…} }`. `global.json` has empty
  `content` and a populated `page_settings`.

Use Format B when the deliverable is "a reusable design kit" (no full site
import). This is the default for design-only work.

---

## Shared internals

Regardless of format, the actual design lives in two places that are identical
between formats:

1. **The element tree** inside each template's `content` array — see
   `element-tree.md` and `widgets-reference.md`.
2. **The global styles object** — `settings` (A) or `page_settings` (B) — see
   `global-styles.md`. The field names are the same.

So: choose the wrapper (A or B), but author the inner `content` and global
styles the same way for both.
