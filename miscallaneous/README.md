# Revival Hub Ministry — Midnight Prayer Guide

## Add a new prayer day

1. Create a month folder if it does not exist (for example, `June/`).
2. Add a JavaScript file named for the day (for example, `June/1.js`).
3. Copy the structure from `May/16.js` and update the content. Each file must assign its data to `window.PRAYER_DAY`.
4. Add one entry to `days-manifest.js`:

```js
{
  "month": "June",
  "day": 1,
  "label": "June 1, 2026",
  "path": "June/1.js"
}
```

The selector is generated from the manifest. No changes to `index.html` are needed when adding days.

## Content shape

Each `PRAYER_DAY` object uses:
- `dateKey`: ISO date (`YYYY-MM-DD`)
- `monthFolder`, `fileDay`, `displayDate`, `title`
- `prayers`: array of `{ number, text, scriptures }`
- `scriptures`: array of `{ reference, verse }`
- optional `footer`: `{ note, scriptures, ministry, shortLink }`

Prayer point numbering is rendered sequentially from array order. The current May 16 guide contains 14 prayer points.

## Deployment

Keep `index.html`, `days-manifest.js`, and month folders at the same published root. This is a static site; it can be hosted on GitHub Pages or any static web host. Test through a local web server or the deployed URL rather than opening `index.html` as a `file://` URL, because browsers may restrict local script loading.

## Prayer numbering and capitalization

Prayer entries no longer need a `number` property. The website displays and copies
the prayer number from each entry's array position, so numbering updates automatically
when entries are added, removed, or reordered.

Prayer and scripture wording has been retained; capitalization has been normalized
to sentence case while preserving GODhead names/titles and direct divine pronouns
in prayer text. Review pronoun capitalization in quoted passages where the referent
may be a person rather than GOD.
