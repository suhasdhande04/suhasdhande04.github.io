"""
Builds index.html from the content in data.py.

    python build.py

No libraries needed - only Python's standard library.
"""
from html import escape
from pathlib import Path

import data


def links_html(links, css_class):
    parts = []
    for label, url in links.items():
        external = "" if url.startswith("mailto:") else ' target="_blank" rel="noopener"'
        parts.append(f'<a class="{css_class}" href="{escape(url)}"{external}>{escape(label)}</a>')
    return "\n".join(parts)


def skills_html():
    groups = []
    for group, items in data.SKILLS.items():
        chips = "".join(f"<li>{escape(s)}</li>" for s in items)
        groups.append(f'<div class="skill-group"><h3>{escape(group)}</h3><ul class="chips">{chips}</ul></div>')
    return "\n".join(groups)


def projects_html():
    cards = []
    for p in data.PROJECTS:
        tags = "".join(f"<li>{escape(t)}</li>" for t in p["tags"])
        points = "".join(f"<li>{escape(pt)}</li>" for pt in p["points"])
        links = links_html(p["links"], "card-link") if p["links"] else ""
        cards.append(f"""
        <article class="card">
          <h3>{escape(p["title"])}</h3>
          <p class="subtitle">{escape(p["subtitle"])}</p>
          <ul class="points">{points}</ul>
          <ul class="tags">{tags}</ul>
          <div class="card-links">{links}</div>
        </article>""")
    return "\n".join(cards)


def stats_html():
    return "".join(
        f'<div class="stat"><span class="num">{escape(n)}</span><span class="label">{escape(l)}</span></div>'
        for n, l in data.STATS
    )


def education_html():
    return "\n".join(
        f'<div class="edu"><h3>{escape(e["place"])}</h3><p>{escape(e["degree"])}</p>'
        f'<span class="years">{escape(e["years"])}</span></div>'
        for e in data.EDUCATION
    )


def build():
    template = Path("template.html").read_text(encoding="utf-8")
    about = "".join(f"<p>{escape(p)}</p>" for p in data.ABOUT)
    resume_btn = ""
    if Path(data.RESUME_PDF).exists():
        resume_btn = f'<a class="btn primary" href="{data.RESUME_PDF}" download>Download Resume</a>'

    page = (template
            .replace("{{NAME}}", escape(data.NAME))
            .replace("{{TAGLINE}}", escape(data.TAGLINE))
            .replace("{{INTRO}}", escape(data.INTRO))
            .replace("{{PHOTO}}", data.PHOTO)
            .replace("{{RESUME_BUTTON}}", resume_btn)
            .replace("{{HERO_LINKS}}", links_html(data.LINKS, "btn"))
            .replace("{{STATS}}", stats_html())
            .replace("{{ABOUT}}", about)
            .replace("{{SKILLS}}", skills_html())
            .replace("{{PROJECTS}}", projects_html())
            .replace("{{EDUCATION}}", education_html())
            .replace("{{FOOTER_LINKS}}", links_html(data.LINKS, "foot-link")))

    Path("index.html").write_text(page, encoding="utf-8")
    print("Built index.html")


if __name__ == "__main__":
    build()
