#!/usr/bin/env python3
"""Assemble RH Standard HTML decks from rh-standard-styles.css + assets."""
from pathlib import Path
import base64
import re

ROOT = Path(__file__).resolve().parents[1]
ICONS_ROOT = Path("/Users/varkrish/Projects/rh/red-hat-icons/src/standard")
css = (ROOT / "template/rh-standard-styles.css").read_text()
logo_svg = (ROOT / "assets/logos/RedHat-logo-inline.svg").read_text().strip()


def b64(rel: str) -> str:
    return base64.b64encode((ROOT / rel).read_bytes()).decode()


def icon_svg(name: str, size: int = 48) -> str:
    """Inline a Red Hat standard icon (CC-BY-4.0) sized for presentations."""
    raw = (ICONS_ROOT / f"{name}.svg").read_text().strip()
    raw = re.sub(
        r"<svg\b([^>]*)>",
        rf'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" '
        rf'width="{size}" height="{size}" fill="currentColor" aria-hidden="true">',
        raw,
        count=1,
    )
    return (
        f'<!-- © Red Hat, Inc. CC-BY-4.0 — @rhds/icons standard/{name} -->\n'
        f"{raw}"
    )


agenda_icon = b64("assets/rh-standard/icons/content-agenda.png")
problem_icon = b64("assets/rh-standard/icons/content-problem.png")
metrics_icon = b64("assets/rh-standard/icons/content-metrics.png")
quote_icon = b64("assets/rh-standard/icons/quote-mark.png")
pillar_icons = {
    k: b64(f"assets/rh-standard/icons/pillar-{k}.png")
    for k in ("crunch", "community", "convenience", "customization")
}
social_icons = {
    "linkedin": b64("assets/rh-standard/icons/social-linkedin.png"),
    "youtube": b64("assets/rh-standard/icons/social-youtube.png"),
    "facebook": b64("assets/rh-standard/icons/social-facebook.png"),
    "twitter": b64("assets/rh-standard/icons/social-twitter.png"),
}

SOCIAL_LINKS = [
    ("linkedin", "linkedin.com/company/red-hat", "https://linkedin.com/company/red-hat"),
    ("youtube", "youtube.com/user/RedHatVideos", "https://youtube.com/user/RedHatVideos"),
    ("facebook", "facebook.com/redhatinc", "https://facebook.com/redhatinc"),
    ("twitter", "twitter.com/RedHat", "https://twitter.com/RedHat"),
]

FOOTER = f"""<div class="slide-footer">
                <span class="version">Version number here V00000</span>
                {logo_svg}
            </div>"""
TICKS = '<div class="rh-ticks" aria-hidden="true"></div>'
CONF = '<div class="confidential">Update <strong>confidential</strong> designator here</div>'

NAV_JS = """
        let currentSlide = 1;
        const totalSlides = document.querySelectorAll('.slide').length;
        document.getElementById('totalSlides').textContent = totalSlides;
        function showSlide(n) {
            const slides = document.querySelectorAll('.slide');
            if (n > totalSlides) currentSlide = totalSlides;
            else if (n < 1) currentSlide = 1;
            else currentSlide = n;
            slides.forEach(s => s.classList.remove('active'));
            slides[currentSlide - 1].classList.add('active');
            document.getElementById('currentSlide').textContent = currentSlide;
            document.getElementById('progressBar').style.width = (currentSlide / totalSlides) * 100 + '%';
            document.getElementById('prevBtn').disabled = currentSlide === 1;
            document.getElementById('nextBtn').disabled = currentSlide === totalSlides;
        }
        function changeSlide(n) { showSlide(currentSlide + n); }
        document.addEventListener('keydown', function(e) {
            if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') changeSlide(-1);
            if (e.key === 'ArrowRight' || e.key === 'ArrowDown') changeSlide(1);
        });
        showSlide(1);
"""

FONT = """    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@300;400;500;700&family=Red+Hat+Text:wght@300;400;500;700&family=Red+Hat+Mono:wght@400;500;700&display=swap" rel="stylesheet">"""


def wrap(title: str, slides: str, comment: str = "") -> str:
    return f"""<!DOCTYPE html>
<!-- =========================================================
  RED HAT HTML PRESENTATION — RH STANDARD LAYOUT
  {comment}
  ========================================================= -->
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
{FONT}
    <style>
{css}
    </style>
</head>
<body>
    <div class="progress-bar" id="progressBar"></div>
    <div class="presentation-container">
        <div class="deck-container">
{slides}
        </div>
    </div>
    <div class="navigation">
        <button class="nav-btn" id="prevBtn" onclick="changeSlide(-1)">&lsaquo;</button>
        <span class="slide-counter">
            <span id="currentSlide">1</span> / <span id="totalSlides"></span>
        </span>
        <button class="nav-btn" id="nextBtn" onclick="changeSlide(1)">&rsaquo;</button>
    </div>
    <script>{NAV_JS}
    </script>
</body>
</html>
"""


def content_slide(title: str, body: str, centered: bool = False, show_accent: bool = False) -> str:
    tclass = "slide-title is-centered" if centered else "slide-title"
    accent = ""
    if show_accent:
        accent = (
            '<div class="title-accent is-centered"></div>'
            if centered
            else '<div class="title-accent"></div>'
        )
    title_block = f'<h1 class="{tclass}">{title}</h1>\n                {accent}' if title else ""
    return f"""
            <div class="slide">
                {TICKS}
                {CONF}
                {title_block}
                <div class="slide-content">
                    {body}
                </div>
                {FOOTER}
            </div>"""


def agenda_like(title: str, items: list[str], icon: str, *, svg: bool = False) -> str:
    lis = "\n".join(f"                            <li>{item}</li>" for item in items)
    if svg:
        icon_html = icon
    else:
        icon_html = f'<img src="data:image/png;base64,{icon}" alt="">'
    body = f"""
                    <div class="agenda-layout">
                        <ul class="content-list is-bullets is-loose">
{lis}
                        </ul>
                        <div class="slide-icon" aria-hidden="true">
                            {icon_html}
                        </div>
                    </div>"""
    return content_slide(title, body, centered=True)


def social_block() -> str:
    rows = []
    for key, label, href in SOCIAL_LINKS:
        rows.append(
            f'''                    <a class="social-row" href="{href}">
                        <img src="data:image/png;base64,{social_icons[key]}" alt="">
                        <span>{label}</span>
                    </a>'''
        )
    return '<div class="ask-social">\n' + "\n".join(rows) + "\n                </div>"


def title_slide(
    main: str,
    sub: str = "",
    active: bool = False,
    ask_body: str | None = None,
    thankyou: bool = False,
    with_social: bool = True,
) -> str:
    active_cls = " active" if active else ""
    # Opening rail title
    if not ask_body and not thankyou:
        return f"""
            <div class="slide{active_cls} title-slide">
                {CONF}
                <div class="title-rail" aria-hidden="true"><span class="title-rail-accent"></span></div>
                <div class="title-copy">
                    <h1 class="main-title">{main}</h1>
                    <p class="subtitle">{sub}</p>
                </div>
                {FOOTER}
            </div>"""

    variant = " is-thankyou" if thankyou else " is-ask"
    body = (
        f'<p class="ask-body">{ask_body}</p>'
        if ask_body
        else (f'<p class="subtitle">{sub}</p>' if sub else "")
    )
    social = social_block() if with_social else ""
    return f"""
            <div class="slide{active_cls} title-slide{variant}">
                {TICKS}
                {CONF}
                <div class="ask-band">
                    <div class="ask-main">
                        <h1 class="main-title">{main}</h1>
                        {body}
                    </div>
                    {social}
                </div>
                <div class="ask-footer">
                    {logo_svg}
                </div>
            </div>"""


def build_base() -> None:
    slides = (
        title_slide("Presentation title", "Subtitle or event name", active=True)
        + agenda_like(
            "Agenda",
            [
                "<strong>Topic one:</strong> Short framing line",
                "<strong>Topic two:</strong> Short framing line",
                "<strong>Topic three:</strong> Short framing line",
                "<strong>Topic four:</strong> Short framing line",
            ],
            agenda_icon,
        )
        + content_slide(
            "By the numbers",
            """
                    <div class="metric-strip">
                        <div class="metric-item"><div class="value">73%</div><div class="label">Primary metric caption</div></div>
                        <div class="metric-item"><div class="value">18</div><div class="label">Secondary metric caption</div></div>
                        <div class="metric-item"><div class="value">Zero</div><div class="label">Tertiary metric caption</div></div>
                        <div class="metric-item"><div class="value">100%</div><div class="label">Fourth metric caption</div></div>
                    </div>
                    <p class="slide-caption">Source note.</p>""",
            show_accent=True,
        )
        + content_slide(
            "Before vs after",
            """
                    <div class="two-col">
                        <div class="col"><div class="col-title">Before</div><ul><li>Point one</li><li>Point two</li><li>Point three</li></ul></div>
                        <div class="col"><div class="col-title">After</div><ul><li>Point one</li><li>Point two</li><li>Point three</li></ul></div>
                    </div>""",
            centered=True,
        )
        + title_slide("Thank you", "Questions and discussion", thankyou=True, with_social=True)
    )
    (ROOT / "template/base-presentation.html").write_text(
        wrap("Presentation Title — Month DD, YYYY", slides, "Canonical skeleton.")
    )


def build_library() -> None:
    slides = (
        title_slide("Component library", "Red Hat Standard HTML layouts", active=True)
        + agenda_like(
            "Agenda",
            [
                "<strong>Topic one:</strong> Framing line",
                "<strong>Topic two:</strong> Framing line",
                "<strong>Topic three:</strong> Framing line",
                "<strong>Topic four:</strong> Framing line",
            ],
            agenda_icon,
        )
        + content_slide(
            "Metric strip",
            """
                    <div class="metric-strip">
                        <div class="metric-item"><div class="value">73%</div><div class="label">Caption</div></div>
                        <div class="metric-item"><div class="value">18</div><div class="label">Caption</div></div>
                        <div class="metric-item"><div class="value">Zero</div><div class="label">Caption</div></div>
                        <div class="metric-item"><div class="value">100%</div><div class="label">Caption</div></div>
                    </div>""",
            show_accent=True,
        )
        + content_slide(
            "Pillar cards",
            """
                    <div class="pillar-grid">
                        <div class="pillar-card"><div class="pillar-title">One</div><div class="pillar-desc">Description.</div></div>
                        <div class="pillar-card"><div class="pillar-title">Two</div><div class="pillar-desc">Description.</div></div>
                        <div class="pillar-card"><div class="pillar-title">Three</div><div class="pillar-desc">Description.</div></div>
                        <div class="pillar-card"><div class="pillar-title">Four</div><div class="pillar-desc">Description.</div></div>
                    </div>""",
            show_accent=True,
        )
        + title_slide("Thank you", "Questions and discussion", thankyou=True, with_social=True)
    )
    (ROOT / "template/component-library.html").write_text(
        wrap("RH Presentation Component Library", slides, "Living style guide.")
    )


if __name__ == "__main__":
    build_base()
    build_library()
    print("Built template/base-presentation.html and template/component-library.html")
