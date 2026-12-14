# cloudnativesweden.org

The site at <https://cloudnativesweden.org>. It lists every cloud native community in Sweden and points to the shared Cloud Native Nordics Slack.

The site is plain HTML and CSS with no build step. GitHub Pages serves the `main` branch as it is.

## Add or fix a community

1. Open `index.html`.
2. Copy one `<article class="card">` block in the Communities section, or one `<a>` row in the "Around Sweden" list.
3. Change the city, name, description and links.
4. Open a pull request.

Please list only groups that have held an event in the last 12 months.

## Preview locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Files

- `index.html` holds all the content.
- `assets/styles.css` holds the styles.
- `assets/logo.svg` is the logo and favicon.
- `assets/fonts/` holds self-hosted Space Grotesk, Manrope and JetBrains Mono (SIL Open Font License).
- `CNAME` sets the custom domain for GitHub Pages.

## Notes

This is a volunteer-run site. It is not affiliated with or endorsed by the CNCF or the Linux Foundation.
