<img src="assets/logo.svg" alt="Cloud Native Sweden logo" width="96">

# Cloud Native Sweden website

The site at <https://cloudnativesweden.org>. It lists every cloud native community in Sweden and points to the shared Cloud Native Nordics Slack.

The site is plain HTML and CSS with no build step. GitHub Pages serves the `main` branch as it is.

## Fix a link or a description

Edit `index.html` and open a pull request. Each city is one `<li class="place">` block in the Communities section, ordered north to south.

## Add a city

1. Add a `<li class="place" id="your-city">` block to `index.html`, in latitude order.
2. Add the city to `CITIES` in `tools/map.py`, with the same id, and to `ROUTE` if the dashed line should pass through it.
3. Run `python3 tools/map.py`. It redraws the map inside `index.html`.
4. Update the city count in the hero.
5. Open a pull request.

Please list only groups that have held an event in the last 12 months.

## Preview locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Files

- `index.html` holds all the content, including the generated map.
- `assets/styles.css` holds the styles.
- `assets/logo.svg` is the logo and favicon. `assets/logo-512.png` and `assets/apple-touch-icon.png` are PNG copies of it. `assets/logo-square.png` is the square version used as the GitHub org picture.
- `assets/fonts/` holds self-hosted Familjen Grotesk (SIL Open Font License).
- `tools/map.py` draws the dot map. `tools/sweden.json` is the outline of Sweden from Natural Earth (public domain).
- `CNAME` sets the custom domain for GitHub Pages.

## Notes

This is a volunteer-run site. It is not affiliated with or endorsed by the CNCF or the Linux Foundation.
