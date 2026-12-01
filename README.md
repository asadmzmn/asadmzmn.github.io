# Md Asaduzzaman — Academic Homepage

Personal academic website of **Md Asaduzzaman**, an experimental condensed matter physicist working on superconductivity, quantum materials, and applied superconductivity. The site is built with [Jekyll](https://jekyllrb.com/) using the [Academic Pages](https://github.com/academicpages/academicpages.github.io) template (based on the [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes) theme) and hosted on GitHub Pages.

**Research focus:** magnetic screening, flux penetration, and vortex dynamics in superconducting thin films and multilayer structures, studied with depth-resolved techniques such as muon spin rotation ([μSR](https://cmms.triumf.ca/intro/musr/)) and beta-detected NMR ([β-NMR](https://bnmr.triumf.ca/)) at [TRIUMF](https://triumf.ca/). Ph.D. in Physics, [University of Victoria](https://www.uvic.ca/).

## Table of Contents
- [Site Pages](#site-pages)
- [File Structure](#file-structure)
- [Local Development](#local-development)
- [Updating Content](#updating-content)
  * [Publications](#publications)
  * [Research overview, About and Contact](#research-overview-about-and-contact)
  * [Profile links and icons](#profile-links-and-icons)
- [Styling](#styling)
- [Contact](#contact)
- [Credits](#credits)

## Site Pages

| Page | Permalink | Source |
|------|-----------|--------|
| About | `/about/` | `_pages/about.html` |
| Research | `/posts/` | `_pages/publications.html` |
| Contact | `/contact/` | `_pages/contact.html` |

Each page is a thin HTML wrapper (front matter plus layout) that pulls its text from a Markdown file in `_includes/`. This keeps the content separate from the layout, so text can be edited without touching the page code.

## File Structure

```
.
├── _config.yml                  # site settings, author profile and social links
├── _data/navigation.yml         # top navigation menu
├── _pages/
│   ├── about.html               # About page
│   ├── publications.html        # Research page (overview + publications + Scholar note)
│   └── contact.html             # Contact page
├── _includes/
│   ├── research_intro.md        # short research introduction (About page)
│   ├── about.md                 # education and professional experience (About page)
│   ├── research_overview.md     # research overview (Research page)
│   ├── publications.md          # generated publication list (Research page)
│   └── contact.md               # email, addresses and profile links (Contact page)
├── _sass/_author-intro.scss     # link color and underline styling
├── assets/css/main.scss         # imports the stylesheet partials
├── publications.bib             # source of truth for the publication list
├── pubsFromBib.py               # shared helpers: bib loading and LaTeX-to-HTML cleanup
└── bibToMd.py                   # builds _includes/publications.md from publications.bib
```

## Local Development

**Prerequisites:** Git, [Ruby, Jekyll and Bundler](https://jekyllrb.com/docs/installation/).

```sh
# clone the repository
git clone https://github.com/asadmzmn/<repository-name>.git
cd <repository-name>

# install dependencies and serve the site
bundle install
bundle exec jekyll serve
```

The site is then available at <http://localhost:4000>.

> `_config.yml` and newly added files are **not** live-reloaded. Restart `bundle exec jekyll serve` after editing the config or adding a new include or partial, and hard-refresh the browser (Ctrl+Shift+R) to clear cached CSS.

## Updating Content

### Publications

The publication list is generated from `publications.bib`. Entries are grouped by their `keywords` field: `journal` becomes *Journal Articles* and `conference` becomes *Conference Proceedings*. Entries with any other keyword (for example `proposal`) and lines starting with `%` are skipped.

```sh
pip install "bibtexparser==2.1.0"
python bibToMd.py publications.bib _includes/publications.md
```

This rewrites `_includes/publications.md`, which `_pages/publications.html` includes with `markdownify`. Do not edit that file by hand; changes will be overwritten the next time the script runs. `bibToMd.py` imports `pubsFromBib.py`, so keep the two scripts together.

### Research overview, About and Contact

Edit the Markdown files in `_includes/` directly:

- `research_intro.md` and `about.md` for the About page
- `research_overview.md` for the Research page
- `contact.md` for the Contact page

Jekyll only looks for includes in `_includes/`, so each file name used in an `{% include ... %}` tag must exist in that folder.

### Profile links and icons

Author profile links shown in the sidebar come from the `author:` block in `_config.yml` (`googlescholar`, `researchgate`, `orcid`, `linkedin`, `github`, and so on). The Contact page lists the same links in `_includes/contact.md`, with icons from Font Awesome (`fa ...`) and Academicons (`ai ...`). Use the icon classes from `_includes/author-profile.html` if a newer version of the theme changes them.

## Styling

Link color and underline for the content pages are defined in `_sass/_author-intro.scss` and imported at the end of `assets/css/main.scss`:

```scss
@import "author-intro";
```

The rules apply to the wrapper classes `.author-intro`, `.research-overview`, `.publication-list`, and `.scholar-note`. If the theme's own link styles take precedence, make the selectors more specific, for example `.page .publication-list a`.

## Contact

- Email: [asadm@uvic.ca](mailto:asadm@uvic.ca)
- GitHub: [asadmzmn](https://github.com/asadmzmn)
- LinkedIn: [masaduzz2](https://www.linkedin.com/in/masaduzz2)
- Google Scholar: [profile](https://scholar.google.com/citations?user=WHPCTBwAAAAJ)
- ResearchGate: [Md-Asaduzzaman-18](https://www.researchgate.net/profile/Md-Asaduzzaman-18)
- ORCID: [0000-0003-3050-208X](https://orcid.org/0000-0003-3050-208X)

## Credits

Built on the [Academic Pages](https://github.com/academicpages/academicpages.github.io) template, which is based on the [Minimal Mistakes](https://mmistakes.github.io/minimal-mistakes/) Jekyll theme by Michael Rose.