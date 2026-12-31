# Architecture

## Stack

Static HTML, CSS and JavaScript. The files in the repository are the files the browser receives.

- **No framework, library or build step.** It is one page with little state. What it needs, the browser already has.
- **No third-party requests.** Fonts and images are served from `assets/`. Fonts and icons go in together with their licenses.

## Files

| Path | Role |
| --- | --- |
| `index.html` | Content and structure of the page |
| `styles.css` | Appearance and layout |
| `*.js` | Behavior, one file per independent part of the page |
| `assets/` | Fonts, images and icons |
| `tools/` | Scripts that generate files of `assets/`, and what they read. Run by hand, not published on the site |
| `CNAME` | Custom domain, read by GitHub Pages |
| `_config.yml` | What GitHub Pages must not publish |
| `docs/` | Documentation, not published on the site |

## Logo

"KENEDY" and "a developer" are one SVG each, with the outlines of the letters taken from their fonts. To generate them again:

```
uv run tools/logo.py
```

- **Not text in those fonts**, because the page would have to download them before showing the name, and the browser does not give out the outlines, which the entrance animation follows.
- **Not a single SVG**, so that the CSS can size and place each one without knowing the drawing.

## Publishing

GitHub Pages serves the root of the `main` branch. Every push to `main` goes live, with no staging environment in between: a branch is tested locally before the merge.

GitHub Pages publishes through Jekyll, which copies the files of the site unchanged and would also publish the documentation. `_config.yml`, the Jekyll configuration, lists what stays out. A new file at the root that is not part of the site goes into that list.

## Progressive enhancement

The content is in the HTML. CSS and JavaScript improve it and are never required to read it:

- without JavaScript, all the text and links are visible and work;
- an animation never holds the content back: if it is skipped, interrupted or fails, the page shows its final state;
- a control that only works with JavaScript is hidden without it.
