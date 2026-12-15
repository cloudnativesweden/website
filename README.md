<img src="assets/logo.svg" alt="Cloud Native Sweden logo" width="96">

# Cloud Native Sweden website

The source for <https://cloudnativesweden.org>, a page that lists the cloud native meetup groups in Sweden.

The site is hand-written HTML and CSS, with a short script, `assets/site.js`, for the light and dark switch and the event dates. There is no build step. GitHub Pages serves the `main` branch.

## Change the page

Edit `index.html` and open a pull request. Groups are listed alphabetically by city.

Events are in `events.html`, in date order. Set `data-until` to the last day of the event, as `YYYY-MM-DD`. The page hides an event after that day. The home page reads its next meetups from the same list.

To put a new city on the map, add a link with a `<circle>` and a `<text>` to the SVG in `index.html`. The position comes from the city's coordinates:

```
x = (longitude - 10.9) * 11.54
y = (69.15 - latitude) * 25
```

## Preview

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Credits

- Typeface: Familjen Grotesk, SIL Open Font License.
- Map outline: Natural Earth, public domain.

The site is not affiliated with or endorsed by the CNCF or the Linux Foundation.
