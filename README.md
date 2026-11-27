# Yantrific website

Static HTML/CSS/JS site. No framework, no dependencies.

## Structure

```
site/                 # everything that gets deployed
  index.html          # homepage
  styles.css          # shared design system
  site.js             # shared behaviour and animations
  services/*.html     # generated, do not edit by hand
  industries/*.html   # generated, do not edit by hand
  404.html            # generated
  og.png              # link-preview image
  sitemap.xml         # generated, with robots.txt
build-pages.py        # copy for all service and industry pages lives here
scripts/build.mjs     # copies site/ to dist/ for Vercel
vercel.json           # build settings, clean URLs, redirects
```

## Editing copy

- Homepage: edit `site/index.html`.
- Service and industry pages: edit the data in `build-pages.py`, then run `python3 build-pages.py` from the repo root.

## Preview locally

```bash
python3 scripts/serve.py 4321    # clean URLs, like Vercel
```

## Deploy

Pushing to `main` deploys on Vercel. `vercel.json` sets the build (`npm run build`, output `dist`) and
`cleanUrls`, so `/services/agentic-systems` works without `.html`.
