# Element tree & settings anatomy

A template's `content` is an ordered array of **element nodes**. Containers nest
children in their `elements` array; widgets are leaves.

## Node shape

```json
{
  "id": "a1b2c3d",
  "elType": "container",
  "isInner": false,
  "settings": { },
  "elements": [ ],
  "widgetType": "heading"   // ONLY when elType == "widget"
}
```

- `id` — unique 7–8 char lowercase hex per document. Generate with
  `scripts/new_id.py`. Reusing ids breaks the editor.
- `elType` — one of:
  - `container` (modern flexbox/grid wrapper — **prefer this**),
  - `widget` (a leaf element; needs `widgetType`),
  - `section` + `column` (legacy layout; only when matching old content).
- `isInner` — `true` for a nested container/section, else `false`.
- `settings` — all content + styling (see below).
- `elements` — child nodes (empty `[]` for widgets).

A top-level page is usually an array of root `container` nodes, each holding a
section of the page.

## The `settings` object

Holds both **content** (text, image, list items…) and **style** (spacing,
colors, typography, background…). Notable value shapes:

### Size / number value
```json
{"unit": "px", "size": 24, "sizes": []}
```
Units: `px`, `%`, `em`, `rem`, `vh`, `vw`, `deg`, `custom`. `sizes` is used by
slider/range controls (usually `[]`).

### Dimensions (padding/margin/border-radius/border-width)
```json
{"unit":"px","top":"10","right":"30","bottom":"10","left":"30","isLinked":false}
```
`isLinked:true` means all sides share one value.

### Media / image
```json
{"url":"https://…/img.jpg","id":123,"size":"","alt":"","source":"library"}
```
Empty placeholder media is `{"url":"","id":"","size":""}`.

### Icon
```json
{"value":"fas fa-check","library":"fa-solid"}
```
Libraries seen: `fa-solid`, `fa-regular`, `fa-brands`, `ekiticons`, `jkiticon`,
custom icon libraries. For inline SVG, `value` is an object with `url`+`id`.

### Repeater (lists, e.g. icon-list, social-icons)
An array of item objects, each with its own `_id` (7-hex) plus the item fields.

## Common container settings

```json
{
  "flex_direction": "column",            // row | column (+ _tablet/_mobile)
  "content_width": "boxed",              // boxed | full
  "boxed_width": {"unit":"px","size":1290,"sizes":[]},
  "flex_justify_content": "center",
  "flex_align_items": "center",
  "flex_gap": {"unit":"px","size":20,"top":"20","left":"20","isLinked":true},
  "min_height": {"unit":"vh","size":100,"sizes":[]},
  "padding": {"unit":"px","top":"80","right":"0","bottom":"80","left":"0","isLinked":false},
  "background_background": "classic",    // classic | gradient | video
  "background_color": "#0E121D",
  "background_image": {"url":"…","id":1,"size":""},
  "background_overlay_background": "classic",
  "__globals__": {"background_color": "globals/colors?id=secondary"}
}
```

For gradients: `background_background:"gradient"`, `background_color` (stop A),
`background_color_b` (stop B), `background_gradient_type` (`linear`|`radial`),
`background_gradient_angle` / `background_gradient_position`.

## Common style sub-prefixes on any element

These underscore-prefixed keys apply to the element wrapper (the "Advanced"
tab), available on every widget and container:

- `_margin`, `_padding` — dimensions for the element itself.
- `_element_id` — custom CSS id; `_css_classes` — custom CSS classes.
- `_z_index`, `_element_width`, `_flex_size`, `_flex_grow`, `_flex_align_self`.
- `_background_background` + `_background_*` — wrapper background.
- `motion_fx_*`, `_animation` — entrance/scroll animations.
- `custom_css` — per-element CSS (Elementor Pro). See `custom-code.md`.

## `__globals__` — token binding

A sibling of the literal settings, mapping setting keys to design tokens:

```json
"__globals__": {
  "title_color": "globals/colors?id=primary",
  "typography_typography": "globals/typography?id=secondary"
}
```
When present and non-empty, the global wins. Keep the literal value too as a
fallback. See `global-styles.md`.

## `__dynamic__` — dynamic tags

Maps a setting to a dynamic value (links, post fields, site url). Value is an
Elementor shortcode tag:

```json
"__dynamic__": {
  "link": "[elementor-tag id=\"5caaef3\" name=\"site-url\" settings=\"%7B%7D\"]"
}
```
`settings` is URL-encoded JSON. Use for internal links (`internal-url` with
`{"type":"post","post_id":"206"}`), post title/excerpt/featured image on
single/archive templates, etc. For plain static links use a normal `link`
object instead: `{"url":"https://…","is_external":"true","nofollow":""}`.

## Authoring tips

- Build pages out of root containers (one per visual section). Nest containers
  for columns/cards; set `flex_direction` + `flex_gap` for layout.
- Compose from `assets/snippets/*.json` and edit text/icons/colors rather than
  writing nodes by hand.
- Always regenerate `id`s when copying a snippet (and any repeater `_id`s).
- Keep `settings` minimal — only include keys you actually set; Elementor fills
  the rest with defaults. Empty media/gallery placeholders are optional.
