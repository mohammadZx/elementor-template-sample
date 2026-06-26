#!/usr/bin/env python3
"""Generate a single-file Elementor landing page JSON (MarkaWorks services style)."""
import json
import secrets
import sys


def rid():
    return secrets.token_hex(4)[:7]


class IdGen:
    def __init__(self):
        self.used = set()

    def __call__(self):
        while True:
            i = rid()
            if i not in self.used:
                self.used.add(i)
                return i


g = IdGen()

# MarkaWorks design tokens
C = {
    "lime": "#9DFF20",
    "dark_green": "#345C00",
    "black": "#000000",
    "white": "#FFFFFF",
    "text": "#B3B3B3",
    "muted": "#888888",
    "card": "#111111",
    "border": "#FFFFFF1A",
    "glow": "#9DFF2018",
}
FONT = "Inter"


def dim(top, right=None, bottom=None, left=None, unit="px", linked=False):
    right = right if right is not None else top
    bottom = bottom if bottom is not None else top
    left = left if left is not None else right
    return {
        "unit": unit,
        "top": str(top),
        "right": str(right),
        "bottom": str(bottom),
        "left": str(left),
        "isLinked": linked,
    }


def size(unit, val):
    return {"unit": unit, "size": val, "sizes": []}


def gap(px):
    return {
        "unit": "px",
        "size": px,
        "column": str(px),
        "row": str(px),
        "isLinked": True,
    }


def container(settings=None, elements=None, inner=False):
    return {
        "id": g(),
        "elType": "container",
        "isInner": inner,
        "settings": settings or {},
        "elements": elements or [],
    }


def widget(wtype, settings):
    return {
        "id": g(),
        "elType": "widget",
        "widgetType": wtype,
        "isInner": False,
        "settings": settings,
        "elements": [],
    }


def heading(title, header_size="h1", align="left", color=C["white"], px=None, weight=None):
    s = {
        "title": title,
        "header_size": header_size,
        "align": align,
        "title_color": color,
        "typography_typography": "custom",
        "typography_font_family": FONT,
    }
    if px:
        s["typography_font_size"] = size("px", px)
        s["typography_font_size_tablet"] = size("px", int(px * 0.75))
        s["typography_font_size_mobile"] = size("px", int(px * 0.5))
    if weight:
        s["typography_font_weight"] = str(weight)
    return widget("heading", s)


def text_editor(html, align="left", color=C["text"]):
    return widget(
        "text-editor",
        {
            "editor": html,
            "align": align,
            "text_color": color,
            "typography_typography": "custom",
            "typography_font_family": FONT,
            "typography_font_size": size("px", 16),
            "typography_line_height": size("em", 1.7),
        },
    )


def button(text, url="#contact", align="left"):
    return widget(
        "button",
        {
            "text": text,
            "link": {"url": url, "is_external": "", "nofollow": ""},
            "align": align,
            "size": "md",
            "typography_typography": "custom",
            "typography_font_family": FONT,
            "typography_font_weight": "600",
            "typography_font_size": size("px", 15),
            "button_text_color": C["black"],
            "background_color": C["lime"],
            "border_radius": dim(0, linked=True),
            "button_padding": dim(16, 32, 16, 32),
            "hover_color": C["white"],
            "button_background_hover_color": C["dark_green"],
        },
    )


def icon_list(items, icon_color=C["lime"]):
    return widget(
        "icon-list",
        {
            "icon_list": [
                {
                    "_id": g(),
                    "text": item,
                    "selected_icon": {"value": "fas fa-circle", "library": "fa-solid"},
                }
                for item in items
            ],
            "space_between": size("px", 10),
            "icon_size": size("px", 6),
            "icon_color": icon_color,
            "text_color": C["text"],
            "icon_typography_typography": "custom",
            "icon_typography_font_family": FONT,
            "text_typography_typography": "custom",
            "text_typography_font_family": FONT,
            "text_typography_font_size": size("px", 15),
        },
    )


def section_wrapper(elements, settings=None):
    base = {
        "content_width": "full",
        "flex_direction": "column",
        "flex_align_items": "stretch",
        "background_background": "classic",
        "background_color": C["black"],
        "padding": dim(100, 0, 100, 0),
        "padding_tablet": dim(80, 24, 80, 24),
        "padding_mobile": dim(64, 16, 64, 16),
    }
    base.update(settings or {})
    return container(base, elements)


def boxed_inner(elements, max_w=1200, gap_px=32, align="stretch"):
    return container(
        {
            "content_width": "boxed",
            "boxed_width": size("px", max_w),
            "flex_direction": "column",
            "flex_gap": gap(gap_px),
            "flex_align_items": align,
            "padding": dim(0, 24, 0, 24),
        },
        elements,
        inner=True,
    )


def service_card(title, subtitle, items):
    return container(
        {
            "flex_direction": "column",
            "flex_gap": gap(20),
            "background_background": "classic",
            "background_color": C["card"],
            "border_border": "solid",
            "border_width": dim(1, linked=True),
            "border_color": C["border"],
            "border_radius": dim(0, linked=True),
            "padding": dim(40, 40, 40, 40),
            "padding_mobile": dim(28, 20, 28, 20),
        },
        [
            heading(title, "h3", color=C["lime"], px=28, weight=600),
            text_editor(f"<p>{subtitle}</p>", color=C["white"]),
            icon_list(items),
        ],
        inner=True,
    )


def hero_section():
    return section_wrapper(
        [
            boxed_inner(
                [
                    heading(
                        "The Work That Moves the Business. Not someday. Not softly. Now.",
                        "h1",
                        px=72,
                        weight=700,
                    ),
                    text_editor(
                        "<p>As an international branding and web design agency, we don't sell creativity — we use it. "
                        "Our brand design agency services close gaps, gain ground, and push brands where they need to go. "
                        "Faster. Sharper. Without detours. Serving clients globally with offices in London, Dubai, and Istanbul.</p>"
                    ),
                    button("View Services", "#services"),
                ],
                gap_px=28,
            )
        ],
        {
            "min_height": size("vh", 90),
            "flex_justify_content": "center",
            "background_background": "gradient",
            "background_color": C["glow"],
            "background_color_b": C["black"],
            "background_gradient_type": "radial",
            "background_gradient_position": "top right",
            "padding": dim(140, 0, 120, 0),
        },
    )


def services_intro():
    return section_wrapper(
        [
            boxed_inner(
                [
                    heading("What We Do. What Moves Brands.", "h2", px=48, weight=700),
                    text_editor(
                        "<p>MarkaWorks is an international brand design agency delivering creative assets designed to perform "
                        "on shelf, on screen, in pitch rooms, and in people's hands. Our brand agency services span global markets "
                        "with presence in London, Dubai, and Istanbul. No fluff. No filler. Just what moves.</p>"
                    ),
                ],
                gap_px=24,
            )
        ],
        {"_element_id": "services"},
    )


def services_list():
    services = [
        (
            "Brand Strategy & Visual Identity",
            "We don't just design your brand; we define its future",
            [
                "Brand Positioning",
                "Audience & Persona Analysis",
                "Naming & Story Building",
                "Brand Voice & Messaging",
                "Competitor Analysis & Differentiation Strategy",
                "Logo & Identity Design",
                "Color, Typography, Grid Systems",
                "Brand Guidelines",
                "Brand Assets (business cards, templates, packaging, etc.)",
            ],
        ),
        (
            "Packaging & Product Design",
            "Your product shouldn't just sit on a shelf. It should live in memory.",
            [
                "Packaging Strategy & Concept Development",
                "Structural Design & Dielines",
                "Label & Graphics Design",
                "Product Mockups & 3D Visualization",
                "Print-Ready Files & Production Support",
                "Sustainable Packaging Solutions",
                "Unboxing Experience Design",
            ],
        ),
        (
            "Website & Digital Design",
            "Not just pretty screens but digital experiences that convert.",
            [
                "UI/UX Design & User Research",
                "Responsive Web Design",
                "E-commerce Design",
                "Landing Page Design",
                "Mobile App Design",
                "Design Systems & Component Libraries",
                "Prototyping & User Testing",
            ],
        ),
        (
            "Sales-Driven Creative",
            "Creative that converts: pitch, sell, persuade.",
            [
                "Pitch Deck Design",
                "Sales Collateral & One-Pagers",
                "Investor Presentations",
                "Product Catalogs",
                "Trade Show Materials",
                "Email Campaign Design",
                "Social Media Creative",
            ],
        ),
        (
            "Ongoing Design Partnership",
            "Not a one-time job. A creative arm for your brand.",
            [
                "Dedicated Design Team",
                "Monthly Design Retainer",
                "Priority Turnaround Times",
                "Ongoing Brand Evolution",
                "Unlimited Revisions",
                "Strategic Design Consultation",
                "Asset Library Management",
            ],
        ),
    ]
    cards = [service_card(t, s, items) for t, s, items in services]
    return section_wrapper(
        [boxed_inner(cards, gap_px=24)],
        {"padding": dim(60, 0, 100, 0)},
    )


def quote_section():
    return section_wrapper(
        [
            boxed_inner(
                [
                    heading(
                        "You don't need a partner to dream bigger. You need one to land harder.",
                        "h2",
                        px=40,
                        weight=700,
                    ),
                    text_editor(
                        "<p>If you've already decided where you're going. We'll make sure you arrive right.</p>",
                        color=C["muted"],
                    ),
                ],
                gap_px=20,
            )
        ],
        {
            "background_background": "classic",
            "background_color": C["card"],
            "border_border": "solid",
            "border_width": dim(1, 0, 1, 0),
            "border_color": C["border"],
        },
    )


def faq_section():
    faqs = [
        (
            "What makes MarkaWorks different?",
            "We don't just design. We build brands that disrupt markets and create emotional connections. "
            "Our work combines strategic thinking with bold creativity to deliver results that matter.",
        ),
        (
            "Do you work with startups?",
            "Startups, scale-ups, and brands ready to disrupt. Those are our people. "
            "We don't do maintenance. We do momentum.",
        ),
        (
            "How long does it take to start your project with MarkaWorks?",
            "We move fast. After our initial conversation, we can typically kick off within 1-2 weeks. "
            "No endless meetings, no bureaucracy, just action.",
        ),
        (
            "What if we don't like the first direction?",
            "We iterate until it's right. Our process includes multiple rounds of refinement, "
            "and we're not satisfied until you're thrilled with the result.",
        ),
        (
            "Why should we trust you?",
            "Our work speaks for itself. We've helped brands go from unknown to unforgettable, "
            "and we bring that same energy and expertise to every project.",
        ),
        (
            "Do you offer full-service creative?",
            "Yes. From brand strategy to web design, from content creation to digital marketing; "
            "we handle it all. One team, one vision, zero handoffs.",
        ),
    ]
    toggle = widget(
        "toggle",
        {
            "tabs": [
                {
                    "_id": g(),
                    "tab_title": q,
                    "tab_content": f"<p>{a}</p>",
                }
                for q, a in faqs
            ],
            "border_color": C["border"],
            "title_color": C["white"],
            "tab_active_color": C["lime"],
            "content_color": C["text"],
            "title_typography_typography": "custom",
            "title_typography_font_family": FONT,
            "title_typography_font_weight": "600",
            "title_typography_font_size": size("px", 18),
            "content_typography_typography": "custom",
            "content_typography_font_family": FONT,
            "content_typography_font_size": size("px", 15),
            "content_typography_line_height": size("em", 1.7),
        },
    )
    return section_wrapper(
        [
            boxed_inner(
                [
                    heading("Frequently Asked Questions", "h2", px=48, weight=700),
                    toggle,
                ],
                gap_px=40,
            )
        ],
        {"_element_id": "faq"},
    )


def cta_section():
    return section_wrapper(
        [
            boxed_inner(
                [
                    heading("Let's make the work they'll copy.", "h2", align="center", px=52, weight=700),
                    text_editor(
                        "<p>Work with a 35+ team of the industry's top 1% talent.</p>",
                        align="center",
                        color=C["muted"],
                    ),
                    container(
                        {
                            "flex_direction": "row",
                            "flex_justify_content": "center",
                            "padding": dim(0, 0, 0, 0),
                        },
                        [button("Talk to an expert now", "#contact")],
                        inner=True,
                    ),
                ],
                gap_px=24,
                align="center",
            )
        ],
        {
            "_element_id": "contact",
            "background_background": "gradient",
            "background_color": C["dark_green"],
            "background_color_b": C["black"],
            "background_gradient_type": "linear",
            "background_gradient_angle": size("deg", 135),
            "padding": dim(120, 0, 120, 0),
        },
    )


def build():
    return {
        "version": "0.4",
        "title": "MarkaWorks Services Landing",
        "type": "page",
        "metadata": {
            "template_type": "single-page",
            "include_in_zip": "1",
            "elementor_pro_required": None,
            "wp_page_template": "elementor_canvas",
        },
        "content": [
            hero_section(),
            services_intro(),
            services_list(),
            quote_section(),
            faq_section(),
            cta_section(),
        ],
        "page_settings": {
            "hide_title": "yes",
            "background_background": "classic",
            "background_color": C["black"],
            "custom_css": (
                "body.elementor-page{background-color:#000000;}"
                " .elementor-widget-heading h1,"
                " .elementor-widget-heading h2,"
                " .elementor-widget-heading h3{letter-spacing:-0.02em;}"
            ),
        },
    }


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "markaworks-services-landing.json"
    doc = build()
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
    print(f"Wrote {out} ({len(doc['content'])} sections, {len(g.used)} element ids)")


if __name__ == "__main__":
    main()
