# Responsive design & RTL / language handling

Covers requirement #6: responsive layouts that respect the user's language.

## Breakpoints

Default Elementor breakpoints (set in global styles):

- `viewport_md` = 768  → `tablet` and below
- `viewport_lg` = 1025 → `laptop`/`desktop` boundary

Optional extra breakpoints (enable the **Additional Custom Breakpoints**
experiment): `mobile_extra`, `tablet_extra`, `laptop`, `widescreen`.

## Responsive setting keys

A setting applies to **desktop by default**. Override smaller screens by
appending a device suffix to the same key:

| Suffix | Device |
|---|---|
| *(none)* | Desktop (base) |
| `_laptop` | Laptop |
| `_tablet_extra` | Tablet Extra |
| `_tablet` | Tablet (≤ `viewport_md`) |
| `_mobile_extra` | Mobile Extra |
| `_mobile` | Mobile |
| `_widescreen` | Widescreen (≥) |

Examples:

```json
"padding":        {"unit":"px","top":"120","right":"0","bottom":"120","left":"0","isLinked":false},
"padding_tablet": {"unit":"px","top":"60","right":"20","bottom":"60","left":"20","isLinked":false},
"padding_mobile": {"unit":"px","top":"40","right":"16","bottom":"40","left":"16","isLinked":false},

"flex_direction": "row",
"flex_direction_tablet": "column",

"typography_font_size":        {"unit":"px","size":64,"sizes":[]},
"typography_font_size_mobile": {"unit":"px","size":42,"sizes":[]}
```

In the global typography tokens, responsive variants live inside each token
(e.g. `typography_font_size_tablet`, `typography_line_height_mobile`).

### Responsive checklist for every template

1. Stack multi-column containers on tablet/mobile: add
   `flex_direction_tablet: "column"` (and `_mobile` if needed).
2. Reduce section `padding`/`margin` for `_tablet` and `_mobile`.
3. Scale display/hero type down with `font_size_tablet` / `font_size_mobile`.
4. Re-center text on small screens: `align_mobile: "center"`,
   `text_align_mobile: "center"`.
5. Hide/show per device with `responsive_description` / the
   `hide_desktop`/`hide_tablet`/`hide_mobile` (`"hidden-desktop"` etc.) classes
   when a section is device-specific.
6. Set images to fluid sizes and check `min_height`/`min_height_mobile` on hero
   containers.

## RTL / language direction

Elementor inherits page direction from the WordPress site locale; there is no
single "rtl: true" flag in the template JSON. To make a kit read correctly in a
right-to-left language (Persian فارسی, Arabic العربية, Hebrew, Urdu):

1. **Alignment**: set text/elements to `align: "right"` and
   `text_align: "right"` (the natural start side for RTL). Use `_mobile`
   variants as needed.
2. **Icon position**: put icons after text with `icon_align: "row-reverse"` on
   buttons, and `position: "right"` on `icon-box`.
3. **Flex order**: for rows that must visually mirror, either set
   `flex_direction: "row-reverse"` or rely on the site's RTL stylesheet (which
   flips `row` automatically). Prefer letting the RTL stylesheet flip; only set
   `row-reverse` for intentional mirrors.
4. **Spacing**: design padding/margins symmetrically where possible so RTL
   flipping looks correct; when asymmetric, remember left/right swap under RTL.
5. **Fonts**: choose a family with full glyph coverage for the language:
   - Persian/Arabic self-hosted: `iranyekan`, `iransans`, `payda`, `Vazirmatn`,
     `Estedad`, `Sahel` (register in `custom-fonts.json`, Format A — see
     `global-styles.md`).
   - Persian/Arabic via Google Fonts: `Vazirmatn`, `Noto Naskh Arabic`,
     `Cairo`, `Tajawal`, `Almarai`.
   - Set `default_generic_fonts` and the `body_/h1_…/button_` typography
     families to the chosen font.
6. **Number/ligature polish**: a global `custom_css` like
   `h1,h2,h3,h4,h5,h6,p{font-feature-settings:'ss01' 1,'salt' 1;}` improves
   Persian rendering (as seen in the sample kit).
7. **Content language**: write the demo text in the user's language. Keep
   field/setting keys in English (they are Elementor's API).

When the user states a language, infer direction (Persian/Arabic/Hebrew/Urdu →
RTL; most others → LTR) and apply the above automatically.
