# Widget Catalog (from repository analysis)

Counts from all JSON files in `sample-1/`, `sample-2/`, `sample-3/`.

## Native Elementor Widgets

| widgetType | Count | Notes |
|------------|-------|-------|
| `heading` | 624 | `title`, `header_size`, `align` |
| `image` | 268 | Media library refs |
| `icon-box` | 227 | Icon + title + description |
| `text-editor` | 179 | HTML in `editor` |
| `button` | 144 | Links, icons, hover states |
| `icon-list` | 138 | Bullet/feature lists |
| `divider` | 94 | Section separators |
| `icon` | 70 | Standalone icons |
| `social-icons` | 53 | Footer social links |
| `spacer` | 14 | Vertical spacing |
| `form` | 9 | Elementor Pro forms |
| `counter` | 8 | Animated numbers |
| `google_maps` | 5 | Map embed |
| `image-carousel` | 4 | Image sliders |
| `video` | 1 | Self-hosted/YouTube |
| `nav-menu` | 2 | Pro navigation |
| `testimonial-carousel` | 2 | Pro carousel |
| `rating` | 15 | Star ratings |
| `search` | 1 | Search widget |
| `html` | 0* | *Supported but unused in samples — use for custom code |

### Theme Builder (Pro)

| widgetType | Count |
|------------|-------|
| `post-info` | 2 |
| `theme-post-content` | 2 |
| `share-buttons` | 2 |
| `post-comments` | 2 |
| `posts` | 2 |
| `archive-posts` | 1 |
| `author-box` | 1 |
| `theme-post-featured-image` | 1 |

## Jeg Elementor Kit (`jeg-elementor-kit`)

Required in `sample-2/manifest.json`.

| widgetType | Count | Key settings prefix |
|------------|-------|---------------------|
| `jkit_heading` | 56 | `sg_title_*`, `st_*` |
| `jkit_button` | 24 | `sg_button_*` |
| `jkit_accordion` | 6 | `sg_accordion_*` |
| `jkit_icon_box` | 4 | `sg_icon_box_*` |
| `jkit_mailchimp` | 2 | Newsletter |
| `jkit_post_block` | 2 | Blog cards |
| `jkit_post_title` | 1 | Dynamic post title |
| `jkit_post_author` | 1 | |
| `jkit_post_date` | 1 | |
| `jkit_post_featured_image` | 1 | |
| `jkit_post_terms` | 1 | |
| `jkit_post_comment` | 1 | |
| `jkit_search` | 1 | |
| `jkit_category_list` | 1 | |
| `jkit_post_list` | 1 | |
| `jkit_client_logo` | 1 | Logo grid |
| `jkit_video_button` | 1 | Play button overlay |
| `jkit_countdown` | 1 | Coming soon |
| `jkit_nav_menu` | 1 | Alternative nav |

### jkit_heading settings map

| Setting | Purpose |
|---------|---------|
| `sg_title_text` | Main title (`{{focused}}` syntax for highlight) |
| `sg_title_before` | Text before focus |
| `sg_title_focused` | Highlighted word |
| `sg_subtitle_heading` | Subtitle |
| `sg_title_html_tag` | h1–h6 |
| `sg_title_concept` | `highlight`, etc. |
| `st_general_alignment_responsive_mobile` | Mobile align |
| `st_title_color_responsive` | Title color (use `__globals__`) |

## ElementsKit Lite

Required in `sample-1` and `sample-3`.

| widgetType | Count |
|------------|-------|
| `elementskit-video` | 8 |
| `elementskit-accordion` | 8 |
| `elementskit-testimonial` | 4 |
| `elementskit-blog-posts` | 4 |
| `elementskit-heading` | 3 |
| `elementskit-post-list` | 1 |
| `elementskit-header-search` | 1 |

### elementskit-header-search (sample-1 header)

```json
{
  "widgetType": "elementskit-header-search",
  "settings": {
    "ekit_search_placeholder_text": "جستجو...",
    "ekit_search_icons": { "value": "icon icon-search11", "library": "ekiticons" },
    "ekit_search_icon_font_size": { "unit": "px", "size": 22 }
  }
}
```

## MetForm

Required in `sample-2` for contact forms.

| widgetType | Count |
|------------|-------|
| `metform` | 1 |
| `mf-text` | 2 |
| `mf-telephone` | 2 |
| `mf-textarea` | 1 |
| `mf-button` | 1 |

Use `templates/metform-contact.json` as reference for form structure.

## Icon Libraries

| library value | Plugin |
|---------------|--------|
| `fa-solid`, `fa-regular`, `fa-brands` | Font Awesome (built-in) |
| `ekiticons` | ElementsKit |
| `skb_cife-themify-icon` | Skyboot Custom Icons |
| `ti-*` | Themify via Skyboot |

Example:

```json
"selected_icon": { "value": " ti-arrow-top-left", "library": "skb_cife-themify-icon" }
```

## Plugin → Widget Dependency Matrix

| If manifest includes… | You may use… |
|-----------------------|--------------|
| Elementor only | Native widgets |
| Elementor Pro | `nav-menu`, `form`, Theme Builder widgets, header/footer types |
| Jeg Kit | All `jkit_*` |
| ElementsKit Lite | All `elementskit-*` |
| MetForm | `metform`, `mf-*` |
| Skyboot Custom Icons | `skb_cife-*` icon libraries |
