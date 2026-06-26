# Custom HTML / CSS / JS and external libraries

Covers requirement #4: produce custom code and load libraries when a native
widget can't do the job. Prefer native widgets first (portable, no Pro/plugins);
drop to custom code only when needed.

## 1. HTML widget (inline HTML + CSS + JS)

The core `html` widget renders raw markup, `<style>`, and `<script>` inline. It
needs no plugin and is the most portable way to embed custom code.

```json
{
  "id": "c0de001",
  "elType": "widget",
  "widgetType": "html",
  "isInner": false,
  "settings": {
    "html": "<div class=\"promo\"><h3>Custom block</h3></div>\n<style>.promo{padding:24px;border-radius:12px;background:#0E121D;color:#fff}</style>\n<script>document.querySelectorAll('.promo').forEach(function(el){el.addEventListener('click',function(){console.log('clicked')})});</script>"
  },
  "elements": []
}
```

Notes:
- All quotes inside `html` must be escaped (`\"`); newlines as `\n`. The whole
  value is a single JSON string.
- Scope CSS to a unique class to avoid leaking styles.
- Scripts run on the front end; guard against double-init if the block can
  appear multiple times.

## 2. Per-element custom CSS (Elementor Pro)

Any element supports a `custom_css` string under its `settings` (Advanced →
Custom CSS). Use `selector` to target the element wrapper:

```json
"settings": {
  "custom_css": "selector{transition:transform .3s}selector:hover{transform:translateY(-6px)}"
}
```
This requires Elementor Pro — if the kit must be Pro-free, put the same rules in
an `html` widget `<style>` scoped by a custom class instead (see #4).

## 3. Custom classes / ids for styling hooks

Add stable hooks via the Advanced tab keys on any element:

```json
"_element_id": "pricing-hero",
"_css_classes": "is-featured dark-section"
```
Then target them from global `custom_css`, a page `custom_css`, or an `html`
widget `<style>`.

## 4. Global / page-level CSS

- **Global CSS**: the global styles object accepts `custom_css` (a string) that
  applies site-wide. Good for `@font-face`, resets, font-feature-settings, and
  utility classes. See `global-styles.md`.
- **Page CSS**: a page/template's top-level `settings.custom_css` applies to
  that page only (Elementor Pro). For Pro-free, use an `html` widget at the top
  of the page.

## 5. Loading external libraries (CDN)

To use a third-party library (AOS, Swiper, GSAP, Chart.js, a font, an icon
set…), load it from a CDN. Two approaches:

### a) Inline via an HTML widget (portable, no plugin)
Place one HTML widget high on the page that injects the `<link>`/`<script>`:

```json
{
  "elType":"widget","widgetType":"html","id":"libld01","isInner":false,
  "settings":{"html":"<link rel=\"stylesheet\" href=\"https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.css\">\n<script src=\"https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.js\"></script>\n<script>window.addEventListener('load',function(){if(window.AOS){AOS.init({duration:700,once:true});}});</script>"},
  "elements":[]
}
```
Then add `data-aos="fade-up"` etc. via the element's `_css_classes` won't carry
attributes — instead wrap target markup inside the HTML widget, or use a small
script that adds attributes by selector.

### b) Site-wide via Custom Code (Elementor Pro) or theme
For libraries needed on every page, instruct the user to add the CDN tags via
**Elementor → Custom Code** (Pro) or the theme's header/footer hooks. Note this
in the kit's help/README; it can't live inside a single template JSON.

### Library guidance
- Pin a specific version in the CDN URL (don't use `@latest`).
- Prefer `defer`/load-on-`window.load` to avoid blocking render.
- Use SRI/`crossorigin` when the user cares about integrity.
- Avoid duplicating a library Elementor already bundles (e.g. Swiper is
  available in Elementor; reuse `window.Swiper` if present before loading your
  own).

## 6. When to use which

| Need | Use |
|---|---|
| One-off embed / widget Elementor lacks | `html` widget |
| Tweak an existing widget's style | `custom_css` (Pro) or scoped `<style>` in `html` |
| Reusable utility classes / @font-face | global `custom_css` |
| Whole-page CSS | page `settings.custom_css` (Pro) or top `html` widget |
| Third-party JS lib on one page | `html` widget with CDN tags |
| Third-party JS lib site-wide | Elementor Custom Code / theme hooks (document it) |

Always keep custom code minimal, scoped, and accessible. Validate the final
JSON (the `html`/`custom_css` strings are easy to break) with
`scripts/validate_kit.py`.
