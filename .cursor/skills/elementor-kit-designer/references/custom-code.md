# Custom HTML, CSS & JavaScript

## Method 1: HTML Widget (recommended for JS libraries)

```json
{
  "id": "d4e5f6a7",
  "settings": {
    "html": "<link rel=\"stylesheet\" href=\"https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.css\" />\n<div class=\"swiper mySwiper\"><div class=\"swiper-wrapper\"><div class=\"swiper-slide\">Slide 1</div></div></div>\n<script src=\"https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.js\"><\/script>\n<script>\ndocument.addEventListener('DOMContentLoaded',function(){\n  new Swiper('.mySwiper',{loop:true,autoplay:{delay:3000}});\n});\n<\/script>"
  },
  "elements": [],
  "isInner": false,
  "widgetType": "html",
  "elType": "widget"
}
```

**JSON escaping rules:**
- Escape closing script tags: `<\/script>`
- Escape quotes inside strings or use `\n` for newlines
- No unescaped backslashes

## Method 2: Element Custom CSS

Per-widget or per-container in `settings`:

```json
"_element_custom_css": "selector .elementor-widget-container {\n  backdrop-filter: blur(12px);\n  -webkit-backdrop-filter: blur(12px);\n}\nselector:hover {\n  transform: translateY(-4px);\n  transition: transform 0.3s ease;\n}"
```

`selector` is replaced by Elementor with the element's unique selector.

Use for:
- Hover effects beyond native controls
- Glassmorphism, clip-path, complex animations
- Targeting child elements

## Method 3: Site Global CSS

### Envato kits — `templates/global.json`

```json
"page_settings": {
  "custom_css": ".elementor-button { transition: all 0.3s ease; }\n.my-section { position: relative; }"
}
```

### Pro export — `site-settings.json`

```json
"settings": {
  "custom_css": "h1,h2,h3,h4,h5,h6,p{font-feature-settings:'ss01' 1,'salt' 1;font-variant-ligatures:discretionary-ligatures;}"
}
```

Listed in manifest `site-settings` array as `"settings-custom-css"`.

## Method 4: text-editor widget (CSS only, limited)

Embed `<style>` in `editor` field (works but less clean):

```json
{
  "widgetType": "text-editor",
  "settings": {
    "editor": "<style>.custom-class { opacity: 0.9; }</style><p>Visible content</p>"
  }
}
```

Prefer HTML widget or global CSS for maintainability.

---

## Common Library Patterns

### Swiper slider

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.css">
<div class="swiper"><div class="swiper-wrapper">...</div><div class="swiper-pagination"></div></div>
<script src="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.js"></script>
<script>new Swiper('.swiper',{pagination:{clickable:true}});</script>
```

### AOS (Animate On Scroll)

```html
<link href="https://unpkg.com/aos@2.3.4/dist/aos.css" rel="stylesheet">
<div data-aos="fade-up">Content</div>
<script src="https://unpkg.com/aos@2.3.4/dist/aos.js"></script>
<script>AOS.init({duration:800,once:true});</script>
```

### GSAP

```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script>
gsap.from('.hero-title',{opacity:0,y:50,duration:1});
</script>
```

### Lottie

```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/lottie-web/5.12.2/lottie.min.js"></script>
<div id="lottie"></div>
<script>
lottie.loadAnimation({container:document.getElementById('lottie'),renderer:'svg',loop:true,autoplay:true,path:'/path/to/animation.json'});
</script>
```

### Google Fonts (if not in Elementor globals)

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
```

Prefer Elementor typography globals over CDN fonts when possible.

---

## CSS Variables from Globals

Elementor exposes globals as CSS variables:

```css
selector {
  color: var(--e-global-color-primary);
  font-family: var(--e-global-typography-text-font-family);
  background: var(--e-global-color-9b0476e);
}
```

Custom color `_id` `9b0476e` → `--e-global-color-9b0476e`

Use in `_element_custom_css` and HTML widget `<style>` blocks for consistency.

---

## JavaScript Best Practices

1. Wrap in `DOMContentLoaded` or place HTML widget after target elements
2. Use unique class names prefixed with kit slug (e.g. `.hubnest-slider`)
3. Avoid jQuery unless WordPress already loads it
4. Do not duplicate library loads — one HTML widget per page for shared libs
5. Keep init code minimal; put complex logic in external file loaded via `<script src>`

---

## Advanced: Motion effects (native)

Elementor supports motion without custom JS:

```json
"_animation": "fadeInUp",
"_animation_delay": 200,
"motion_fx_motion_fx_scrolling": "yes",
"motion_fx_translateY_effect": "yes"
```

Prefer native animations when sufficient; use custom JS for carousels, counters sync, etc.

---

## Security Notes

- Never embed user-provided raw HTML without sanitization
- Avoid `eval()` in custom scripts
- Use HTTPS CDN URLs only
- Minimize inline script size for performance
