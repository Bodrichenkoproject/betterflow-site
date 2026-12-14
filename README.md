# betterflow.club

Static build of betterflow.club, deployed by Netlify from `site/`.

- `site/` — published files (Netlify publish directory, no build command).
- `tools/build.py` — adds an Insights article: `python3 tools/build.py site <slug>`.
- `tools/articles.py` — article content.

## CSS fixes
Responsive fixes live in `tools/fixes.css`. After editing it run
`python3 tools/apply_css.py site` — it bundles the base CSS + fixes into a new
content-hashed `_next/static/chunks/bf-<hash>.css` (needed because `/_next/static/*`
is cached as immutable) and repoints every page to it.
