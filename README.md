# My Portfolio

Live at **https://suhasdhande04.github.io**

A static portfolio site generated with a small Python script. No JavaScript,
no frameworks - just Python, HTML and CSS.

## How it works

| File | What it is |
|---|---|
| `data.py` | All the text: name, about, skills, projects, education |
| `template.html` | The page layout with `{{PLACEHOLDERS}}` |
| `build.py` | Reads `data.py`, fills the template, writes `index.html` |
| `style.css` | All the styling, including the animated photo ring and card hover effects |
| `assets/` | Photo and resume PDF |

## Updating the site

1. Edit `data.py` (for example, add a new project to `PROJECTS`)
2. Run `python build.py`
3. Commit and push - GitHub Pages updates in a minute

To add a "Download Resume" button, put your resume at `assets/resume.pdf`
and rebuild.

## Things worth knowing for interviews
- `html.escape()` is used on every value so text can't break the HTML
- The layout uses CSS Grid (`auto-fit, minmax(...)`) so cards wrap on small screens
- The spinning ring is a `conic-gradient` with a CSS `@keyframes` animation
