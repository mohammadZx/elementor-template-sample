#!/usr/bin/env python3
"""Generate an Elementor global-styles object from a brand spec.

Turns a small brand spec (palette + fonts + breakpoints) into a valid Elementor
global styles file, with the four system colors/typography tokens, theme-style
defaults, and matching ``__globals__`` bindings.

Output wrapper depends on --format:
  * envato     -> templates/global.json  (page_settings)   [default]
  * elementor  -> site-settings.json     (settings)

Spec JSON (all keys optional; sensible defaults applied):
{
  "title": "My Kit",
  "colors": {"primary":"#FF5E14","secondary":"#FFFFFF","text":"#0E121D","accent":"#E3E2E2"},
  "custom_colors": [{"title":"BG Dark","color":"#0D0D11"}],
  "fonts": {"heading":"Vazirmatn","body":"Vazirmatn","button":"Vazirmatn"},
  "type_scale": {"h1":80,"h2":55,"h3":40,"h4":30,"h5":24,"h6":18,"body":16,"button":16},
  "default_generic_fonts": "Sans-serif",
  "container_width": 1280,
  "viewport_md": 768,
  "viewport_lg": 1025,
  "rtl": true,
  "custom_css": ""
}

Usage:
    python3 build_global_styles.py spec.json --format envato    > global.json
    python3 build_global_styles.py spec.json --format elementor > site-settings.json
    python3 build_global_styles.py --example                     # print a sample spec
"""
import argparse
import json
import secrets
import sys


def rid() -> str:
    return secrets.token_hex(4)[:7]


def size(unit, val):
    return {"unit": unit, "size": val, "sizes": []}


DEFAULT_SPEC = {
    "title": "Global Kit Styles",
    "colors": {
        "primary": "#6C5CE7",
        "secondary": "#0E121D",
        "text": "#5A5A66",
        "accent": "#FFFFFF",
    },
    "custom_colors": [],
    "fonts": {"heading": "Outfit", "body": "Inter", "button": "Outfit"},
    "type_scale": {
        "h1": 80, "h2": 55, "h3": 40, "h4": 30, "h5": 24, "h6": 18,
        "body": 16, "button": 16,
    },
    "default_generic_fonts": "Sans-serif",
    "container_width": 1280,
    "viewport_md": 768,
    "viewport_lg": 1025,
    "rtl": False,
    "custom_css": "",
}


def deep_merge(base, override):
    out = dict(base)
    for k, v in (override or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def typo(font, weight, px, *, line=1.2, transform=None, tablet=None, mobile=None):
    d = {
        "typography_typography": "custom",
        "typography_font_family": font,
        "typography_font_weight": str(weight),
        "typography_font_size": size("px", px),
        "typography_line_height": size("em", line),
    }
    if transform:
        d["typography_text_transform"] = transform
    if tablet:
        d["typography_font_size_tablet"] = size("px", tablet)
    if mobile:
        d["typography_font_size_mobile"] = size("px", mobile)
    return d


def build_settings(spec):
    c = spec["colors"]
    cc = spec.get("custom_colors", [])
    fh = spec["fonts"].get("heading", "Outfit")
    fb = spec["fonts"].get("body", fh)
    fbtn = spec["fonts"].get("button", fh)
    ts = spec["type_scale"]

    # ----- tokens -----
    system_colors = [
        {"_id": "primary", "title": "Primary", "color": c["primary"]},
        {"_id": "secondary", "title": "Secondary", "color": c["secondary"]},
        {"_id": "text", "title": "Text", "color": c["text"]},
        {"_id": "accent", "title": "Accent", "color": c["accent"]},
    ]
    custom_colors = [
        {"_id": rid(), "title": e.get("title", "Custom"), "color": e["color"]}
        for e in cc
    ]

    system_typography = [
        dict(_id="primary", title="H1",
             **typo(fh, 700, ts["h1"], line=1.1, transform="capitalize",
                    tablet=int(ts["h1"] * 0.8), mobile=int(ts["h1"] * 0.56))),
        dict(_id="secondary", title="H2",
             **typo(fh, 700, ts["h2"], line=1.1, transform="capitalize",
                    tablet=int(ts["h2"] * 0.9), mobile=int(ts["h2"] * 0.7))),
        dict(_id="text", title="Body",
             **typo(fb, 400, ts["body"], line=1.6)),
        dict(_id="accent", title="H3",
             **typo(fh, 600, ts["h3"], line=1.2, transform="capitalize",
                    tablet=int(ts["h3"] * 0.8), mobile=int(ts["h3"] * 0.7))),
    ]
    id_h4, id_h5, id_h6, id_btn = rid(), rid(), rid(), rid()
    custom_typography = [
        dict(_id=id_h4, title="H4", **typo(fh, 600, ts["h4"], line=1.2)),
        dict(_id=id_h5, title="H5", **typo(fh, 500, ts["h5"], line=1.2)),
        dict(_id=id_h6, title="H6", **typo(fh, 400, ts["h6"], line=1.2)),
        dict(_id=id_btn, title="Button",
             **typo(fbtn, 600, ts["button"], line=1.2, transform="capitalize")),
    ]

    align = "right" if spec.get("rtl") else "left"

    settings = {
        "template": "default",
        "system_colors": system_colors,
        "custom_colors": custom_colors,
        "system_typography": system_typography,
        "custom_typography": custom_typography,
        "default_generic_fonts": spec.get("default_generic_fonts", "Sans-serif"),
        "container_width": size("px", spec.get("container_width", 1280)),
        "page_title_selector": "h1.entry-title",
        "viewport_md": spec.get("viewport_md", 768),
        "viewport_lg": spec.get("viewport_lg", 1025),

        # ----- theme-style literal fallbacks -----
        "body_color": c["text"],
        "body_typography_typography": "custom",
        "body_typography_font_family": fb,
        "body_typography_font_size": size("px", ts["body"]),
        "body_typography_font_weight": "400",
        "body_typography_line_height": size("em", 1.6),
        "link_normal_color": c["primary"],
        "link_normal_typography_typography": "custom",
        "link_normal_typography_font_family": fb,
        "link_normal_typography_text_decoration": "none",
        "h1_typography_typography": "custom", "h1_typography_font_family": fh,
        "h1_color": c["secondary"],
        "h2_typography_typography": "custom", "h2_typography_font_family": fh,
        "h2_color": c["secondary"],
        "h3_typography_typography": "custom", "h3_typography_font_family": fh,
        "h3_color": c["secondary"],
        "h4_typography_typography": "custom", "h4_typography_font_family": fh,
        "h5_typography_typography": "custom", "h5_typography_font_family": fh,
        "h6_typography_typography": "custom", "h6_typography_font_family": fh,
        "button_typography_typography": "custom",
        "button_typography_font_family": fbtn,
        "button_typography_font_size": size("px", ts["button"]),
        "button_typography_font_weight": "600",
        "button_text_color": c["secondary"],
        "button_background_color": c["primary"],
        "button_hover_text_color": c["accent"],
        "button_hover_background_color": c["text"],
        "button_border_radius": {"unit": "px", "top": "6", "right": "6",
                                  "bottom": "6", "left": "6", "isLinked": True},
        "button_padding": {"unit": "px", "top": "14", "right": "32",
                            "bottom": "14", "left": "32", "isLinked": False},
        "image_border_radius": {"unit": "px", "top": "12", "right": "12",
                                 "bottom": "12", "left": "12", "isLinked": True},

        # ----- token bindings -----
        "__globals__": {
            "body_typography_typography": "globals/typography?id=text",
            "body_color": "globals/colors?id=text",
            "link_normal_color": "globals/colors?id=primary",
            "link_normal_typography_typography": "globals/typography?id=text",
            "h1_typography_typography": "globals/typography?id=primary",
            "h1_color": "globals/colors?id=secondary",
            "h2_typography_typography": "globals/typography?id=secondary",
            "h2_color": "globals/colors?id=secondary",
            "h3_typography_typography": "globals/typography?id=accent",
            "h3_color": "globals/colors?id=secondary",
            "h4_typography_typography": f"globals/typography?id={id_h4}",
            "h5_typography_typography": f"globals/typography?id={id_h5}",
            "h6_typography_typography": f"globals/typography?id={id_h6}",
            "button_typography_typography": f"globals/typography?id={id_btn}",
            "button_text_color": "globals/colors?id=secondary",
            "button_background_color": "globals/colors?id=primary",
            "button_hover_text_color": "globals/colors?id=accent",
            "button_hover_background_color": "globals/colors?id=text",
        },
        "_default_text_align": align,
    }
    if spec.get("custom_css"):
        settings["custom_css"] = spec["custom_css"]
    elif spec.get("rtl"):
        settings["custom_css"] = (
            "h1,h2,h3,h4,h5,h6,p{font-feature-settings:'ss01' 1,'salt' 1;}"
        )
    return settings


def main():
    p = argparse.ArgumentParser(description="Build Elementor global styles")
    p.add_argument("spec", nargs="?", help="path to brand-spec JSON")
    p.add_argument("--format", choices=("envato", "elementor"), default="envato")
    p.add_argument("--example", action="store_true",
                   help="print an example spec and exit")
    args = p.parse_args()

    if args.example:
        print(json.dumps(DEFAULT_SPEC, indent=2, ensure_ascii=False))
        return

    user_spec = {}
    if args.spec:
        with open(args.spec, encoding="utf-8") as fh:
            user_spec = json.load(fh)
    elif not sys.stdin.isatty():
        user_spec = json.load(sys.stdin)
    spec = deep_merge(DEFAULT_SPEC, user_spec)

    settings = build_settings(spec)

    if args.format == "elementor":
        out = {"content": [], "settings": settings}
    else:
        out = {
            "version": "0.4",
            "title": spec.get("title", "Global Kit Styles"),
            "type": "section",
            "metadata": {
                "template_type": "global-styles",
                "include_in_zip": "1",
                "elementor_pro_required": None,
                "additional_template_information": [
                    "These are the global theme styles configured through the "
                    "Elementor Theme Styles area."
                ],
                "wp_page_template": "default",
            },
            "content": [],
            "page_settings": settings,
        }
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
