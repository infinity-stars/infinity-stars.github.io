# Yuxing Liu — Personal Website

Source for [infinity-stars.github.io](https://infinity-stars.github.io/).

The site is intentionally build-free: GitHub Pages serves the committed HTML, CSS, and JavaScript directly. There are no Ruby, Node, theme, or third-party front-end dependencies.

## Structure

- `index.html` — all homepage content, including the publication list
- `assets/css/main.css` — the complete responsive visual system
- `assets/js/main.js` — mobile navigation, active-section state, and footer year
- `images/profile.jpg` — optimized profile photograph
- `files/Yuxing_Liu_CV.pdf` — downloadable CV
- `404.html` — custom not-found page
- `about/` and `publications/` — small redirects that preserve old links

## Local preview

From the repository root:

```bash
python3 -m http.server 4173
```

Then open `http://localhost:4173/`.

## Updating content

Edit `index.html`. Selected publications are grouped under `#publications`; copy an existing `<li class="publication-item">` block when adding a paper. Add an optional `<p class="publication-summary">` for a short description.

To add a paper image, place the image under `images/publications/`, add `has-media` to that publication's `<li>` class, and use the commented `<figure class="publication-media">` example in the first publication block. Papers without an image automatically keep the text-only layout.

News items are grouped under `#news`. Copy the existing `<li class="news-item">` block, update the `<time datetime="YYYY-MM">` value and message, and keep the newest item first.

Pushes to the configured GitHub Pages branch publish automatically.
