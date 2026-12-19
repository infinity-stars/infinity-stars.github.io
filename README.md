# Yuxing Liu — Personal Website

Source for [infinity-stars.github.io](https://infinity-stars.github.io/).

The site is intentionally build-free: GitHub Pages serves the committed HTML, CSS, and JavaScript directly. There are no Ruby, Node, theme, or third-party front-end dependencies.

## Structure

- `index.html` — all homepage content, including the publication list
- `blogs/` — standalone HTML posts linked from the homepage
- `assets/css/main.css` — the complete responsive visual system
- `assets/js/main.js` — mobile navigation, active-section state, and footer year
- `images/profile.jpg` — optimized profile photograph
- `files/Yuxing_Liu_CV.pdf` — downloadable CV
- `404.html` — custom not-found page
- `about/` and `publications/` — small redirects that preserve old links

## Local preview

From the repository root:

```bash
python3 preview.py
```

Open `http://127.0.0.1:4173/`. The preview server resolves paths like `/blogs/BATH` to `blogs/BATH.html`, just like GitHub Pages.

## Updating content

Edit `index.html`. Selected publications are grouped under `#publications`; copy an existing `<li class="publication-item">` block when adding a paper. Add an optional `<p class="publication-summary">` for a short description.

To add a paper image, place the image under `images/publications/`, add `has-media` to that publication's `<li>` class, and use the commented `<figure class="publication-media">` example in the first publication block. Papers without an image automatically keep the text-only layout.

News items are grouped under `#news`. Copy the existing `<li class="news-item">` block, update the `<time datetime="YYYY-MM">` value and message, and keep the newest item first.

To add a blog post, save the HTML file in `blogs/` and copy a `<li class="blog-item">` to the top of `#blog` in `index.html`. Update the date and linked title, then introduce the main question in one sentence for readers new to the work. Omit `.html` in both the homepage link and the post URL in `sitemap.xml`.

Pushes to the configured GitHub Pages branch publish automatically.
