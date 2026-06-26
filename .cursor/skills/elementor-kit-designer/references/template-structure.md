# Template Structure Reference

## Element Tree

```
content[] (root containers)
└── container (elType: "container")
    ├── container (isInner: true)
    │   ├── widget (widgetType: "heading")
    │   └── widget (widgetType: "button")
    └── container (isInner: true)
        └── widget (widgetType: "image")
```

## Container Settings (Flexbox)

Modern kits use Flexbox containers (not legacy `section`/`column`).

| Setting | Values | Purpose |
|---------|--------|---------|
| `flex_direction` | `row`, `column` | Layout direction |
| `flex_justify_content` | `flex-start`, `center`, `flex-end`, `space-between` | Main axis |
| `flex_align_items` | `stretch`, `center`, `flex-start`, `flex-end` | Cross axis |
| `flex_gap` | `{ column, row, isLinked, unit, size }` | Gap between children |
| `flex_wrap` | `wrap` | Wrap on small screens |
| `content_width` | `full`, `boxed` | Container width mode |
| `width` | `{ unit: "%", size: 50 }` | Child container width |
| `boxed_width` | `{ unit: "px", size: 1290 }` | Max content width |
| `min_height` | `{ unit: "px", size: 75 }` | Section height |
| `position` | `absolute` | Overlay positioning |

## Background Settings

```json
"background_background": "classic",
"background_color": "#060608",
"background_image": { "url": "...", "id": 30, "size": "", "alt": "", "source": "library" },
"background_position": "center center",
"background_size": "cover",
"background_repeat": "no-repeat",
"background_overlay_background": "classic",
"background_overlay_opacity": { "unit": "px", "size": 0.8 }
```

### Gradient

```json
"background_background": "gradient",
"background_color": "#FFFFFF",
"background_color_b": "#FF5E14",
"background_color_stop": { "unit": "%", "size": 79 },
"background_color_b_stop": { "unit": "%", "size": 21 },
"background_gradient_angle": { "unit": "deg", "size": 105 }
```

### Slideshow (sample-1 home)

```json
"background_background": "slideshow",
"background_slideshow_gallery": [
  { "id": "30", "url": "..." },
  { "id": "31", "url": "..." }
],
"background_slideshow_ken_burns": "yes"
```

## Spacing

```json
"padding": { "unit": "px", "top": "100", "right": "0", "bottom": "100", "left": "0", "isLinked": false },
"margin": { "unit": "px", "top": "-130", "right": "0", "bottom": "0", "left": "0", "isLinked": false },
"border_radius": { "unit": "px", "top": "10", "right": "10", "bottom": "10", "left": "10", "isLinked": true },
"border_width": { "unit": "px", "top": "0", "right": "0", "bottom": "1", "left": "0", "isLinked": false }
```

## Widget: heading

```json
{
  "id": "abc12345",
  "settings": {
    "title": "Section Title",
    "header_size": "h2",
    "align": "center",
    "align_mobile": "center",
    "__globals__": {
      "title_color": "globals/colors?id=primary",
      "typography_typography": "globals/typography?id=secondary"
    }
  },
  "elements": [],
  "isInner": false,
  "widgetType": "heading",
  "elType": "widget"
}
```

## Widget: text-editor

```json
{
  "settings": {
    "editor": "<p>Paragraph with <strong>bold</strong> text.</p>",
    "__globals__": {
      "text_color": "globals/colors?id=text",
      "typography_typography": "globals/typography?id=text"
    },
    "align_mobile": "center",
    "_padding": { "unit": "px", "top": "0", "right": "100", "bottom": "0", "left": "0", "isLinked": false },
    "_padding_mobile": { "unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": true }
  },
  "widgetType": "text-editor",
  "elType": "widget"
}
```

## Widget: button

```json
{
  "settings": {
    "text": "Get Started",
    "link": { "url": "#", "is_external": false, "nofollow": false },
    "selected_icon": { "value": "fas fa-arrow-right", "library": "fa-solid" },
    "icon_align": "right",
    "icon_indent": { "unit": "px", "size": 7 },
    "__globals__": {
      "button_text_color": "globals/colors?id=text",
      "background_color": "globals/colors?id=d49ac81",
      "typography_typography": "globals/typography?id=accent"
    },
    "__dynamic__": {
      "link": "[elementor-tag id=\"fa974ee\" name=\"internal-url\" settings=\"%7B%22type%22%3A%22post%22%2C%22post_id%22%3A%22257%22%7D\"]"
    }
  },
  "widgetType": "button",
  "elType": "widget"
}
```

## Widget: image

```json
{
  "settings": {
    "image": {
      "url": "https://example.com/image.jpg",
      "id": 36,
      "size": "",
      "alt": "Description",
      "source": "library"
    },
    "image_size": "custom",
    "image_custom_dimension": { "width": "", "height": "42" },
    "link_to": "custom",
    "align": "left",
    "object-fit": "contain",
    "__dynamic__": {
      "link": "[elementor-tag id=\"282afd5\" name=\"site-url\" settings=\"%7B%7D\"]"
    }
  },
  "widgetType": "image",
  "elType": "widget"
}
```

## Widget: icon-box

```json
{
  "settings": {
    "selected_icon": { "value": "fas fa-check", "library": "fa-solid" },
    "title_text": "Feature Title",
    "description_text": "Feature description text.",
    "position": "top",
    "__globals__": {
      "title_color": "globals/colors?id=primary",
      "description_color": "globals/colors?id=text",
      "primary_color": "globals/colors?id=d49ac81"
    }
  },
  "widgetType": "icon-box",
  "elType": "widget"
}
```

## Widget: nav-menu (Elementor Pro)

```json
{
  "settings": {
    "menu_name": "Menu",
    "menu": "header-menu",
    "align_items": "center",
    "pointer": "none",
    "full_width": "stretch",
    "menu_space_between": { "unit": "px", "size": 35 },
    "padding_vertical_menu_item": { "unit": "px", "size": 25 },
    "toggle_icon_normal": { "value": "fas fa-bars", "library": "fa-solid" },
    "toggle_icon_active": { "value": "fas fa-times", "library": "fa-solid" },
    "__globals__": {
      "menu_typography_typography": "globals/typography?id=520c191",
      "color_menu_item": "globals/colors?id=secondary"
    }
  },
  "widgetType": "nav-menu",
  "elType": "widget"
}
```

## Widget: icon-list

```json
{
  "settings": {
    "icon_list": [
      {
        "text": "List item",
        "selected_icon": { "value": "fas fa-check", "library": "fa-solid" },
        "_id": "item001",
        "link": { "url": "", "is_external": "", "nofollow": "", "custom_attributes": "" }
      }
    ],
    "__globals__": {
      "icon_color": "globals/colors?id=d49ac81",
      "text_color": "globals/colors?id=primary"
    }
  },
  "widgetType": "icon-list",
  "elType": "widget"
}
```

## Theme Builder widgets

Used in single-post, archive, 404 templates:

- `theme-post-title`, `theme-post-content`, `theme-post-featured-image`
- `post-info`, `post-comments`, `share-buttons`, `author-box`
- `archive-posts`, `posts`

## Metadata per template type

### Header (Pro + Envato)

```json
"metadata": {
  "template_type": "section-header",
  "elementor_library_type": "header",
  "elementor_pro_conditions": ["include/general"],
  "elementor_pro_required": "1"
}
```

### 404

```json
"type": "error-404",
"metadata": {
  "template_type": "single-404",
  "elementor_library_type": "error-404",
  "elementor_pro_conditions": ["include/singular/not_found404"]
}
```
