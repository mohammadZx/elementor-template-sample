# Widget reference

Catalog of widget types observed in the sample kits, with their key `settings`.
`widgetType` is the value used on a `{"elType":"widget", ...}` node. Core
Elementor widgets work everywhere; prefixed widgets need their plugin (see
`manifest-reference.md`).

> Tip: copy a matching file from `assets/snippets/` and edit it instead of
> writing settings from memory.

## Core Elementor widgets

### `heading`
```json
{"title":"About us","header_size":"h2","align":"right",
 "__globals__":{"typography_typography":"globals/typography?id=secondary","title_color":"globals/colors?id=primary"}}
```
`header_size`: `h1`–`h6`, `div`, `span`, `p`. `align`(+responsive): `left`|`center`|`right`.

### `text-editor`
```json
{"editor":"<p>Rich text / HTML paragraph.</p>","align":"right",
 "typography_typography":"custom","typography_font_family":"iransans",
 "__globals__":{"text_color":"globals/colors?id=text"}}
```
`editor` accepts inline HTML.

### `button`
```json
{"text":"Apply Now","link":{"url":"#","is_external":"","nofollow":""},
 "selected_icon":{"value":"fas fa-arrow-right","library":"fa-solid"},
 "icon_align":"row-reverse","align":"left","size":"md",
 "__globals__":{"typography_typography":"globals/typography?id=accent",
   "button_text_color":"globals/colors?id=secondary","background_color":"globals/colors?id=primary"}}
```
`icon_align`: `row`|`row-reverse` (use `row-reverse` to place the icon on the
left, useful for RTL). `size`: `xs`|`sm`|`md`|`lg`|`xl`.

### `image`
```json
{"image":{"id":22,"url":"https://…/logo.png"},"image_size":"full",
 "link_to":"custom","align":"right"}
```
`image_size`: `full`,`large`,`medium`,`thumbnail`,`custom`. `link_to`:
`none`|`file`|`custom`.

### `icon`
```json
{"selected_icon":{"value":"fas fa-plus","library":"fa-solid"},"align":"center",
 "size":{"unit":"px","size":27,"sizes":[]},
 "__globals__":{"primary_color":"globals/colors?id=primary"}}
```

### `icon-box`
```json
{"selected_icon":{"value":"fas fa-home","library":"fa-solid"},
 "title_text":"Design & Build","description_text":"Short copy.",
 "position":"right","text_align":"right","view":"framed","shape":"square",
 "icon_size":{"unit":"px","size":24,"sizes":[]},
 "__globals__":{"primary_color":"globals/colors?id=primary","title_color":"globals/colors?id=text"}}
```
`position`/`text_align`: `left`|`center`|`right`. `view`: `default`|`stacked`|`framed`.

### `icon-list`
```json
{"icon_list":[
   {"text":"Item one","selected_icon":{"value":"fas fa-check","library":"fa-solid"},"_id":"aed5d8a"},
   {"text":"Item two","selected_icon":{"value":"fas fa-check","library":"fa-solid"},"_id":"42bd1ff"}
 ],
 "space_between":{"unit":"px","size":12,"sizes":[]}}
```
Each item may carry a `link` object or `__dynamic__.link`.

### `social-icons`
```json
{"social_icon_list":[
   {"social_icon":{"value":"fab fa-instagram","library":"fa-brands"},"_id":"c399d91","link":{"url":"https://instagram.com/…"}},
   {"social_icon":{"value":"fab fa-youtube","library":"fa-brands"},"_id":"2fe610f"}
 ],
 "shape":"circle","icon_size":{"unit":"px","size":14,"sizes":[]}}
```

### `divider`
```json
{"style":"dashed","width":{"unit":"%","size":30,"sizes":[]},"align":"right",
 "text":"or","gap":{"unit":"px","size":2,"sizes":[]},
 "__globals__":{"color":"globals/colors?id=primary"}}
```

### `spacer`
```json
{"space":{"unit":"px","size":80,"sizes":[]}}
```

### `counter`
```json
{"starting_number":0,"ending_number":250,"suffix":"+","title":"Projects","duration":2000}
```

### `google_maps`
```json
{"address":"New York","zoom":{"unit":"px","size":12,"sizes":[]},"height":{"unit":"px","size":400,"sizes":[]}}
```

### `form` (Elementor Pro)
Repeater `form_fields[]` (each `{field_type,field_label,placeholder,_id,…}`),
plus `button_text`, `email_to` actions. Requires Elementor Pro.

### `html`
```json
{"html":"<div class=\"my-embed\">…</div>"}
```
Raw HTML/CSS/JS island. See `custom-code.md`.

## Theme-builder / dynamic widgets (single & archive templates)

`nav-menu`, `posts`, `archive-posts`, `post-info`, `post-comments`,
`theme-post-content`, `theme-post-featured-image`, `author-box`,
`share-buttons`, `search`. These pull content dynamically and belong on
`single-*`/`archive` templates (Format A `doc_type`, Format B `template_type`).

## Plugin widgets (require their plugin)

- **ElementsKit** (`elementskit-lite`): `elementskit-heading`,
  `elementskit-accordion`, `elementskit-video`, `elementskit-blog-posts`,
  `elementskit-testimonial`, `elementskit-post-list`, `elementskit-header-search`.
- **Jeg/Jupiter Kit** (`jeg-elementor-kit`): `jkit_heading`, `jkit_button`,
  `jkit_icon_box`, `jkit_accordion`, `jkit_post_block`, `jkit_nav_menu`,
  `jkit_countdown`, `jkit_client_logo`, `jkit_mailchimp`, `jkit_video_button`,
  plus single-post parts `jkit_post_title`,`jkit_post_author`,`jkit_post_date`,
  `jkit_post_featured_image`,`jkit_post_terms`,`jkit_post_comment`.
- **MetForm** (`metform`): `metform` wrapper + field widgets `mf-text`,
  `mf-telephone`, `mf-textarea`, `mf-button`.

When you use a plugin widget, **add the matching plugin to the manifest's
required plugins** (`plugins` for Format A, `required_plugins` for Format B).
Prefer core widgets unless the user needs a plugin-specific feature, to keep
kits portable.
