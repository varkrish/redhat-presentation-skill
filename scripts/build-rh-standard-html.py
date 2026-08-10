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


def build_taco() -> None:
    compare = """
                    <div class="two-col">
                        <div class="col">
                            <div class="col-title">Sad Desk Lunch</div>
                            <ul>
                                <li>Eaten alone at desk, often while responding to Slack messages</li>
                                <li>Consumed rapidly between meetings, barely tasted</li>
                                <li>Forgotten entirely or skipped when calendar gets too full</li>
                                <li>Cold or room temperature at best, sometimes questionable</li>
                                <li>Fuels the dreaded 2pm afternoon energy slump</li>
                            </ul>
                        </div>
                        <div class="col">
                            <div class="col-title">Taco Tuesday</div>
                            <ul>
                                <li>Eaten together in shared space, actual conversation happens</li>
                                <li>Becomes a weekly celebration people genuinely look forward to</li>
                                <li>Impossible to forget when it's literally called Taco Tuesday</li>
                                <li>Warm, fresh, and made-to-order with your preferred toppings</li>
                                <li>Comes with salsa, community, and renewed afternoon energy</li>
                            </ul>
                        </div>
                    </div>"""

    pillars = f"""
                    <div class="pillar-grid">
                        <div class="pillar-card">
                            <div class="pillar-icon"><img src="data:image/png;base64,{pillar_icons['crunch']}" alt="" width="40" height="40"></div>
                            <div class="pillar-title">Crunch</div>
                            <div class="pillar-desc">Texture matters deeply. The structural integrity of a good shell, the snap of fresh vegetables, and the satisfying contrast of crisp and soft create the foundation.</div>
                        </div>
                        <div class="pillar-card">
                            <div class="pillar-icon"><img src="data:image/png;base64,{pillar_icons['community']}" alt="" width="40" height="40"></div>
                            <div class="pillar-title">Community</div>
                            <div class="pillar-desc">Everyone eats together at a shared table during shared time. No more sad solo lunches eaten over keyboards. Cross-functional conversations happen naturally.</div>
                        </div>
                        <div class="pillar-card">
                            <div class="pillar-icon"><img src="data:image/png;base64,{pillar_icons['convenience']}" alt="" width="40" height="40"></div>
                            <div class="pillar-title">Convenience</div>
                            <div class="pillar-desc">One decision, zero debate, maximum liberation. Tuesdays are decided. No more 47-message Slack threads about lunch options or polling the team.</div>
                        </div>
                        <div class="pillar-card">
                            <div class="pillar-icon"><img src="data:image/png;base64,{pillar_icons['customization']}" alt="" width="40" height="40"></div>
                            <div class="pillar-title">Customization</div>
                            <div class="pillar-desc">Everyone builds their own perfect taco. Dietary preferences respected, heat tolerance honored, cilantro opinions accommodated without judgment.</div>
                        </div>
                    </div>"""

    quote = f"""
                    <div class="quote-feature">
                        <div class="quote-visual" aria-hidden="true" style="display:flex;align-items:center;justify-content:center;background:#fff;">
                            <img src="data:image/png;base64,{quote_icon}" alt="" width="96" height="96">
                        </div>
                        <div class="quote-body">
                            <p class="quote-text">&ldquo;Before Taco Tuesday, I ate lunch at my desk 4 days a week and honestly couldn't tell you what I'd eaten by 4pm. Now? I actually talk to people from other teams. And I know what guacamole costs.&rdquo;</p>
                            <div class="quote-attr">Jamie Torres, Very Committed Team Member, Engineering</div>
                        </div>
                    </div>"""

    menu = """
                    <div class="table-container">
                        <table class="leads-table">
                            <thead>
                                <tr><th>Option</th><th>Protein</th><th>Shell Type</th><th>Heat Level</th></tr>
                            </thead>
                            <tbody>
                                <tr><td>Carnitas</td><td>Slow-cooked pork</td><td>Soft corn or flour</td><td>Mild to medium</td></tr>
                                <tr><td>Veggie</td><td>Black beans + grilled vegetables</td><td>Soft corn or flour</td><td>Mild to medium</td></tr>
                                <tr><td>Spicy Chicken</td><td>Chile-marinated chicken</td><td>Soft corn or flour</td><td>Medium to hot</td></tr>
                                <tr><td>Fish</td><td>Crispy or grilled fish</td><td>Soft corn or flour</td><td>Mild</td></tr>
                            </tbody>
                        </table>
                    </div>
                    <p class="slide-caption">All options served with lettuce, tomato, cheese, sour cream, salsa verde, salsa roja, and lime. Guacamole available for small upcharge.</p>"""

    metrics = """
                    <div class="metric-strip">
                        <div class="metric-item"><div class="value">73%</div><div class="label">Increase in reported happiness after shared taco lunch compared to baseline desk lunch days</div></div>
                        <div class="metric-item"><div class="value">18 min</div><div class="label">Average time saved per person by eliminating the daily &ldquo;where should we order from&rdquo; debate</div></div>
                        <div class="metric-item"><div class="value">Zero</div><div class="label">Arguments about toppings when guacamole is extra and optional (down from 4.2 weekly debates)</div></div>
                        <div class="metric-item"><div class="value">100%</div><div class="label">Of surveyed employees who said they'd physically defend Taco Tuesday on their calendar</div></div>
                    </div>
                    <p class="slide-caption">Data collected from pilot program participants and totally legitimate scientific research methods.</p>"""

    slides = (
        title_slide("The Taco Initiative", "A Strategic Framework for Weekly Joy", active=True)
        + agenda_like(
            "Agenda",
            [
                "<strong>The Problem:</strong> Desk lunch fatigue is quietly eroding workplace community and morale",
                "<strong>The Data:</strong> Quantifiable happiness metrics and productivity gains from shared meals",
                "<strong>The Pillars:</strong> Four strategic foundations that make Taco Tuesday work for everyone",
                "<strong>The Menu:</strong> Tactical implementation with universal appeal and customization options",
                "<strong>The Ask:</strong> Next steps for leadership approval and immediate implementation",
            ],
            agenda_icon,
        )
        + agenda_like(
            "The Problem: Desk Lunch Fatigue",
            [
                "Sad desk salads eaten alone while scrolling email and pretending to be productive",
                "Lunch forgotten until 3pm when someone finally notices the hunger headache has arrived",
                "Granola bars consumed over keyboards as back-to-back meetings run long into the afternoon",
                "Productivity may look fine on paper, but morale and community are quietly suffering",
                "We've optimized for efficiency at the cost of human connection and actual lunch breaks",
            ],
            problem_icon,
        )
        + content_slide("Sad Desk Lunch vs. Taco Tuesday", compare, centered=True)
        + content_slide("By the Numbers", metrics, show_accent=True)
        + content_slide("The Four Pillars of Taco Tuesday", pillars, show_accent=True)
        + content_slide("", quote)
        + content_slide("The Menu: Options for Every Preference", menu, show_accent=True)
        + agenda_like(
            "Implementation: The Path Forward",
            [
                "Partner with local taco vendor for weekly delivery starting next Tuesday at 12pm",
                "Establish standing calendar hold: Taco Tuesday 12:00–1:00pm, no meetings allowed",
                "Budget allocation: $12–15 per person weekly, covers meal and minimal guacamole upcharge",
                "Designate communal eating space with adequate seating and napkin supply",
                "Monitor happiness metrics, salsa consumption rates, and cross-team conversation frequency",
            ],
            metrics_icon,
        )
        + title_slide(
            "The Ask",
            ask_body="Approve Taco Tuesday. Institute weekly taco lunches starting next Tuesday. Budget allocation: modest. Cultural impact: significant. Risk of regret: zero.",
        )
    )
    (ROOT / "test/taco-initiative-10-aug-26.html").write_text(
        wrap(
            "The Taco Initiative — A Modest Proposal for Workplace Wellness",
            slides,
            "Fidelity deck aligned to RH Standard PPTX layouts.",
        )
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


def build_hybrid_cloud() -> None:
    """RH Standard deck that auto-picks @rhds/icons from slide keywords."""
    # Keyword → icon (per skills/red-hat-icons §6)
    # Agenda → checklist | Challenge → architecture | Platform → hybrid-cloud…
    checklist = icon_svg("checklist", 96)
    architecture = icon_svg("architecture", 96)
    platform = icon_svg("platform", 96)

    pillars = f"""
                    <div class="pillar-grid">
                        <div class="pillar-card" style="color:#EE0000;">
                            <div class="pillar-icon">{icon_svg("hybrid-cloud-infrastructure", 40)}</div>
                            <div class="pillar-title">Hybrid cloud</div>
                            <div class="pillar-desc">One operating model across on-prem, public cloud, and edge — without locking teams into a single hyperscaler.</div>
                        </div>
                        <div class="pillar-card" style="color:#EE0000;">
                            <div class="pillar-icon">{icon_svg("kubernetes-pod", 40)}</div>
                            <div class="pillar-title">Kubernetes</div>
                            <div class="pillar-desc">Consistent OpenShift platforms so developers ship the same way everywhere, with policy and observability baked in.</div>
                        </div>
                        <div class="pillar-card" style="color:#EE0000;">
                            <div class="pillar-icon">{icon_svg("automation", 40)}</div>
                            <div class="pillar-title">Automation</div>
                            <div class="pillar-desc">Ansible-driven day-2 operations that shrink ticket queues and make infrastructure changes reviewable and repeatable.</div>
                        </div>
                        <div class="pillar-card" style="color:#EE0000;">
                            <div class="pillar-icon">{icon_svg("app-secured", 40)}</div>
                            <div class="pillar-title">Security</div>
                            <div class="pillar-desc">Zero-trust defaults, signed images, and policy-as-code so security is a platform feature — not a late-stage gate.</div>
                        </div>
                    </div>"""

    def tech_tile(icon: str, name: str, detail: str) -> str:
        return f"""
                        <div class="tech-tile">
                            <div class="tech-icon">{icon_svg(icon, 40)}</div>
                            <div class="tech-name">{name}</div>
                            <div class="tech-detail">{detail}</div>
                        </div>"""

    tech = f"""
                    <div class="tech-grid">
{tech_tile("container", "Containers", "Cloud-native workloads packaged once, run anywhere")}
{tech_tile("ai-ml", "AI / ML", "Model serving and MLOps on the same platform")}
{tech_tile("devops", "DevOps", "CI/CD and platform engineering paths that scale")}
{tech_tile("edge", "Edge", "Lightweight clusters closer to customers and data")}
{tech_tile("api", "API", "Managed integration for internal and partner services")}
{tech_tile("data", "Data", "Pipelines and analytics with clear residency controls")}
                    </div>"""

    metrics = """
                    <div class="metric-strip">
                        <div class="metric-item"><div class="value">40%</div><div class="label">Fewer environment-specific tickets after a shared platform baseline</div></div>
                        <div class="metric-item"><div class="value">3×</div><div class="label">Faster provisioning for standard app topologies</div></div>
                        <div class="metric-item"><div class="value">12</div><div class="label">Weeks to a governed multi-cluster landing zone</div></div>
                        <div class="metric-item"><div class="value">1</div><div class="label">Operating model across cloud, data center, and edge</div></div>
                    </div>
                    <p class="slide-caption">Illustrative outcomes from platform engineering programs; replace with your metrics.</p>"""

    compare = """
                    <div class="two-col">
                        <div class="col">
                            <div class="col-title">Fragmented today</div>
                            <ul>
                                <li>Each team invents its own cluster, pipeline, and secrets path</li>
                                <li>Security reviews arrive after the architecture is already shipped</li>
                                <li>Cloud spend grows without a shared capacity or cost model</li>
                                <li>AI experiments sit outside production governance</li>
                            </ul>
                        </div>
                        <div class="col">
                            <div class="col-title">Platform ready</div>
                            <ul>
                                <li>Golden paths for containers, APIs, and data services</li>
                                <li>Policy and observability included by default</li>
                                <li>Hybrid cloud capacity planned as one portfolio</li>
                                <li>AI / ML workloads land on the same secured platform</li>
                            </ul>
                        </div>
                    </div>"""

    slides = (
        title_slide(
            "Hybrid cloud readiness",
            "A platform path for containers, automation, and AI",
            active=True,
        )
        + agenda_like(
            "Agenda",
            [
                "<strong>The challenge:</strong> Fragmented platforms slow delivery and raise risk",
                "<strong>The model:</strong> One hybrid cloud operating model with Kubernetes at the core",
                "<strong>The capabilities:</strong> Automation, security, edge, APIs, and data on shared rails",
                "<strong>The outcomes:</strong> Faster provisioning and fewer environment exceptions",
                "<strong>The ask:</strong> Fund the platform baseline and the first golden paths",
            ],
            checklist,
            svg=True,
        )
        + agenda_like(
            "The challenge: Architecture sprawl",
            [
                "Teams rebuild the same Kubernetes and CI patterns in every business unit",
                "Security and compliance are bolted on late, creating rework and audit friction",
                "Hybrid cloud estates grow without a common identity, network, or observability story",
                "AI / ML pilots cannot graduate because the production path is unclear",
                "Platform engineering is underfunded relative to the number of unique stacks in flight",
            ],
            architecture,
            svg=True,
        )
        + content_slide("Fragmented today vs platform ready", compare, centered=True)
        + content_slide("Four foundations of the platform", pillars, show_accent=True)
        + content_slide("Capability map", tech, show_accent=True)
        + content_slide("By the numbers", metrics, show_accent=True)
        + agenda_like(
            "Next steps for the platform",
            [
                "Stand up a governed OpenShift landing zone for two pilot applications",
                "Publish golden paths for containers, APIs, and automation day-2 operations",
                "Embed security policy-as-code in the pipeline before the next audit cycle",
                "Define edge and AI / ML onboarding criteria on the same platform",
                "Report monthly on provisioning time, ticket volume, and cluster sprawl",
            ],
            platform,
            svg=True,
        )
        + title_slide(
            "The ask",
            ask_body="Approve the hybrid cloud platform baseline for FY. Fund platform engineering, the first golden paths, and a 12-week landing-zone program so delivery teams stop reinventing infrastructure.",
        )
    )
    out = ROOT / "test/hybrid-cloud-readiness-10-aug-26.html"
    out.write_text(
        wrap(
            "Hybrid cloud readiness — 10 Aug 2026",
            slides,
            "RH Standard deck with auto-picked @rhds/icons (standard set).",
        )
    )
    print(f"Built {out.relative_to(ROOT)}")


if __name__ == "__main__":
    build_base()
    build_taco()
    build_library()
    build_hybrid_cloud()
    print("Built base-presentation.html, component-library.html, taco-initiative-10-aug-26.html")
