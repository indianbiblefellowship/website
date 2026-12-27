# Indian Bible Fellowship

Static replica of [indianbiblefellowship.org](https://indianbiblefellowship.org) for Cloudflare Pages. Hosting cost is $0/month on the Cloudflare Pages free plan. The previous site ran on a hosted website builder; this repository has no dependency on that host.

## Pages

| Path | Page |
|---|---|
| `/` | Home |
| `/home` | Redirects to `/` |
| `/what-we-believe` | What We Believe |
| `/fellowship` | Fellowships |
| `/events` | Annual Events |
| `/pictures` | Gallery |
| `/contact` | Contact Us |

## Preview locally

```bash
python3 scripts/serve.py
```

Open [http://127.0.0.1:4173](http://127.0.0.1:4173). The preview server supports clean URLs, the `/home` redirect, and `404.html`.

## Update the monthly Family Fellowship date

1. Open `index.html`.
2. Find the Calendar-Invitation Card near the bottom of the home page. An HTML comment marks the monthly fields.
3. Change the date tile text: `JAN`, `16`, `2027`, and `Saturday, 6:00 PM`. Those values are plain text in `index.html`.
4. If the study focus changes, update the invitation paragraph in the same card.
5. Commit and push. Cloudflare Pages redeploys automatically.

The New Year's Eve invitation was removed from the home page and is retired on January 1. To drop a future special-event invitation card back in, add this block in `index.html` between the Welcome section and the Upcoming Fellowship card:

```html
<section class="invite wrap">
  <div class="invite-desktop">
    <img src="/assets/home/invite-desktop.webp" alt="Event invitation" width="1920" height="1080">
  </div>
  <div class="invite-mobile">
    <img src="/assets/home/invite-mobile.webp" alt="Event invitation" width="1143" height="1600">
  </div>
  <a class="btn" href="/contact">RSVP</a>
</section>
```

Add matching `.invite` styles in `css/site.css` if they are no longer present: center the card, show the desktop image above 767px, and swap to the portrait image on smaller screens.

## Update Annual Events

1. Open `events/index.html`.
2. Edit the event title and the visible date line on the card.
3. Set the same card's `data-date` to that event day in `YYYY-MM-DD` form. For a date range, use the last day so the card stays upcoming until the event ends. Weekend Family Camp currently uses `2027-09-05`.
4. Keep the HTML cards in upcoming order, soonest first. On page load, `js/events.js` reads each `data-date`, lists today and later dates first in chronological order, and moves any date that has already passed to the bottom.
5. Commit and push. Cloudflare Pages redeploys automatically.

Current cards:

- New Year's Eve Service: `2026-12-31`
- Good Friday Service: `2027-03-26`
- Annual Family Picnic: `2027-06-19`
- Weekend Family Camp: `2027-09-05`
- Christmas Service: `2027-12-25`

## Contact form

The form posts to Web3Forms at `https://api.web3forms.com/submit`.

1. Create a free access key at [https://web3forms.com](https://web3forms.com) and set the destination inbox to `indianbiblefellowship@gmail.com`.
2. Open `js/form-config.js`.
3. Set `accessKey` to the Web3Forms access key.
4. Commit and push.

The live access key is already set in `js/form-config.js`. On success, the contact page shows a confirmation message and stays on `/contact`.

## Deploy to Cloudflare Pages

1. Push this repository to GitHub, or connect the existing Git remote.
2. In Cloudflare, open **Workers & Pages** and create a Pages project from the repository.
3. Use these build settings:
   - Framework preset: None
   - Build command: leave empty
   - Build output directory: `/`
4. Deploy. Cloudflare serves the clean URLs and reads `_redirects` for `/home` -> `/`.
5. After the `*.pages.dev` URL looks right, attach `indianbiblefellowship.org`.

### DNS notes

The domain registration stays at the current registrar and is paid through January 7, 2036. Only the previous website plan needs to end, and only after the new site is confirmed live. Do not cancel the domain.

Keep these DNS records when switching the website:

- `TXT` `v=spf1 -all`
- `TXT` DMARC at `_dmarc`
- `TXT` `apple-domain-verification=L0V3sntvpZWxnqvp`

There is no custom email on the domain. The public contact address is the Gmail address in the footer.

Lower the DNS TTL a day before cutover if possible. Keep the current live site published until the Cloudflare site is verified on the domain.

## Image notes

Logos, the favicon, and the 1200x630 social image stay PNG or ICO. Photos are WebP, resized to about 2000px wide for faster loading. All images are served from this repository.
