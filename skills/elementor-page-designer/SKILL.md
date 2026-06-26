---
name: elementor-page-designer
description: >-
  Design, configure, and generate Elementor pages, templates, and full
  Template Kits from JSON. Use this skill whenever the user asks to build or
  edit Elementor content — create global styles (colors, fonts, theme
  defaults), author or tune page/section templates (header, footer, hero,
  pricing, FAQ, etc.), reuse an existing global/site-settings file, inject
  custom HTML/CSS/JS or external libraries, make layouts responsive, handle
  RTL languages such as Persian/Arabic, or produce a complete importable
  Elementor kit with default settings and demo data. Triggers on terms like
  Elementor, المنتور, template kit, کیت المنتور, قالب المنتوری, manifest.json,
  global kit styles, site-settings.json, widget JSON, container, __globals__.
---

# Elementor Page Designer

Author production-ready Elementor JSON: global styles, page/section templates,
and complete importable Template Kits — including responsive + RTL layouts and
custom code/libraries.

این Skill به مدل کمک می‌کند تا فایل‌های JSON المنتور (تنظیمات سراسری، قالب
صفحات و سکشن‌ها، و کیت کامل قابل ایمپورت) را به‌صورت دقیق و استاندارد تولید و
ویرایش کند؛ شامل طراحی ریسپانسیو، پشتیبانی از زبان‌های راست‌به‌چپ (فارسی/عربی)
و افزودن کد و کتابخانه اختصاصی.

## When to use this skill

Use it for any request to:

1. **Create global design settings** — build a palette + typography + theme
   defaults (`global.json` / `site-settings.json`) for a brand. → `references/global-styles.md`
2. **Author or tune a template** — produce/edit a page or section (header,
   footer, hero, pricing, FAQ, team…) tailored to the user's brief. → `references/element-tree.md`, `references/widgets-reference.md`
3. **Reuse provided defaults** — when the user gives a global/site-settings or
   a kit, bind widgets to those globals instead of hardcoding values. → `references/global-styles.md`
4. **Inject custom HTML/CSS/JS or load libraries** — HTML widget, per-element
   custom CSS, custom code, external CDN libraries. → `references/custom-code.md`
5. **Make it responsive for the user's language** — breakpoints, `_tablet` /
   `_mobile` overrides, and RTL handling. → `references/responsive-rtl.md`
6. **Generate a full kit** — manifest + templates + global styles + fonts +
   demo data in an importable folder. → `references/manifest-reference.md`, `scripts/`

## Two kit formats (decide first)

Elementor content ships in two distinct on-disk formats. **Always detect which
one the user wants before generating files.** Full field maps are in
`references/kit-formats.md` and `references/manifest-reference.md`.

| | A. Elementor Kit export | B. Envato Template Kit |
|---|---|---|
| `manifest.json` style | `name`,`elementor_version`,`site-settings[]`,`plugins[]`,`templates{id:…}`,`taxonomies`,`content`,`wp-content` | `manifest_version`,`page_builder`,`kit_version`,`templates[]`,`required_plugins[]`,`images[]` |
| Global styles file | `site-settings.json` (top-level `settings`) | `templates/global.json` (`page_settings`) |
| Templates | `templates/{post_id}.json` + `content/page/{id}.json` | `templates/{slug}.json` |
| Fonts | `custom-fonts.json` | bundled via plugin / Google Fonts |
| Extras | `taxonomies/*.json`, `wp-content/*/*.xml` | `screenshots/*.jpg`, `help.html` |
| Best for | Full site / WordPress import | Distributable design kit (Envato) |

If unsure, prefer **B (Envato Template Kit)** for design-only deliverables and
**A** when the user needs a complete site import with menus, pages and posts.

## Core anatomy you must always get right

Every template's `content` is a tree of **element nodes**. Memorize this shape
(details in `references/element-tree.md`):

```json
{
  "id": "a1b2c3d",
  "elType": "container",            // container | widget | section | column
  "isInner": false,
  "settings": { },                   // all styling + content lives here
  "elements": [ /* child nodes */ ],
  "widgetType": "heading"           // present only when elType == "widget"
}
```

Non-negotiable rules:

- **IDs**: every node needs a unique 7–8 char lowercase hex `id`. Never reuse
  an id within one document. Use `scripts/new_id.py` or generate randomly.
- **Globals over literals**: bind colors/typography to the kit globals via
  `__globals__` (e.g. `"title_color": "globals/colors?id=primary"`). Keep the
  literal fallback too. See `references/global-styles.md`.
- **Sizes** are objects: `{"unit":"px","size":24,"sizes":[]}`. **Spacing** is
  `{"unit":"px","top":"10","right":"0","bottom":"10","left":"0","isLinked":false}`.
- **Responsive** = same key with a suffix: `padding_tablet`, `font_size_mobile`,
  `flex_direction_tablet`. Desktop is the base key. See `references/responsive-rtl.md`.
- **Valid JSON only** — no comments, no trailing commas. Validate before
  delivering with `scripts/validate_kit.py`.

## Recommended workflow

1. **Clarify intent**: which format (A/B)? new kit, single template, or global
   styles only? language/direction? brand colors & fonts? required plugins?
2. **Establish globals first.** Build or read the global styles so every widget
   can reference them. Use `scripts/build_global_styles.py` to turn a brand spec
   (palette + fonts) into a valid global file.
3. **Scaffold the kit** (if generating a full kit) with `scripts/new_kit.py`,
   then fill templates.
4. **Author templates** by composing containers + widgets. Start from
   `assets/snippets/*.json` and `assets/templates/*` rather than from scratch.
5. **Apply responsiveness & RTL** per `references/responsive-rtl.md`.
6. **Add custom code/libraries** only when a native widget can't do it
   (`references/custom-code.md`).
7. **Validate** every JSON file and the manifest with `scripts/validate_kit.py`.
   Fix all errors before finishing.

## Reference index

- `references/kit-formats.md` — the two formats side by side, folder layouts.
- `references/manifest-reference.md` — every manifest field for both formats,
  plus taxonomies & wp-content XML.
- `references/global-styles.md` — colors, typography, theme defaults, fonts,
  `__globals__` binding, reusing provided settings.
- `references/element-tree.md` — node/settings anatomy, units, dynamic tags.
- `references/widgets-reference.md` — catalog of widget types + key settings.
- `references/responsive-rtl.md` — breakpoints, responsive keys, RTL/Persian.
- `references/custom-code.md` — HTML widget, custom CSS/JS, external libraries.

## Assets & scripts

- `assets/templates/` — ready-to-edit starter files (global styles, page,
  header, footer, both manifest formats, site-settings, custom-fonts).
- `assets/snippets/` — single-widget/container JSON snippets to compose pages.
- `scripts/new_id.py` — print unique Elementor element id(s).
- `scripts/build_global_styles.py` — generate a global styles file from a brand
  spec (palette + fonts + breakpoints) for either format.
- `scripts/new_kit.py` — scaffold a full kit folder (A or B) ready to fill.
- `scripts/validate_kit.py` — validate JSON, element tree, ids, globals, and
  manifest references; run before delivering.
