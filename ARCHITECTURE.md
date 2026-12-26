# How torontoeatsandreviews.com works

A plain-language map of the site. Hosted free on GitHub Pages (repo `msjag416/toronto-eats-site`, branch `main`), with the domain at Porkbun. Anything saved to `main` goes live a few minutes later.

## The pages you edit by hand

| File | What it is |
|---|---|
| `index.html` | Homepage. Shows the 7 newest reviews as cards, plus matching Google data (JSON-LD) for those 7. |
| `archive.html` | "More Reviews". Holds **every** review in one list called `const reviews = [ ... ]`. This list is the master copy of all reviews. |
| `sitemap.xml` | The list of pages Google should visit. The builder adds its own pages here; the dates for `index.html` and `archive.html` are still set by hand. |
| `robots.txt` | Tells Google it may visit every page and where the sitemap is. |
| `tvguide.html`, `cityevents.html` | Separate tools, not part of the review system. |
| `thanks.html` | Thank-you page (kept for FormSubmit's standard send). |

## The pages made automatically

`build_review_pages.py` reads the review list in `archive.html` and makes:

| Address | What's on it |
|---|---|
| `/reviews/<name-city>.html` | One page per review: full text, stars, score label, address, directions button, photo if there is one, and 6 related reviews. |
| `/toronto/` | All Toronto reviews (includes North York, Etobicoke, East York, York, Scarborough). |
| `/toronto/restaurants/`, `/toronto/nightlife/`, `/toronto/services/` | Toronto reviews by topic. |
| `/toronto/neighbourhoods/` and `/toronto/neighbourhoods/<name>/` | Toronto reviews by neighbourhood (worked out from the postal code, or the street for a few downtown streets). A neighbourhood needs 3+ reviews to get a page. These are the pages for "restaurant near me" searches. |
| `/toronto/<cuisine>/` (pizza, burgers, caribbean, sushi…) | Toronto reviews by cuisine or feature, found from the business name and review text. Needs 3+ reviews. |
| `/toronto/best-restaurants/` | Every 5-star Toronto restaurant, newest first. |
| `/thumbs/*.webp` | Small, fast copies of the review photos for cards. Made automatically from the full photos. |
| `/hero/*.webp` | 1200px WebP copies of the review photos for the big photo at the top of each review page, so it loads fast on phones. Made automatically. The share image (og:image) still uses the original JPG. |
| `/grand-cayman/` | All Grand Cayman reviews. |
| `/mississauga/` | All Mississauga reviews. |
| `/canada/` | Every Canadian review, grouped by city. |
| `/world/` | Reviews outside Canada and Cayman, grouped by country. |

It also writes:

* `sitemap.xml` (keeps the hand-made entries, adds every page above)
* The neighbourhood and cuisine links on the homepage, between the `<!-- NEIGHBOURHOODS:START -->` and `END` comments. Don't edit between those comments by hand.
* `review-links.json` (the archive uses this to turn each card title into a link to its own page)
* `review-photos.json` (remembers which photo goes with which review, so a photo stays on the review page after its card leaves the homepage)
* `site.css` is the one shared style file for every page (homepage, More Reviews, review pages, city pages). Since Nov 26, 2026 it ends with a "2026 LOOK" block: warm Cloud Dancer paper background (#F0EEE9), orange accents (#E8590C for big words, #BE3F0B for small text so it stays readable), Bricolage Grotesque headings, Inter body text, frosted menu bars, pressable buttons, cards that lift on hover, hand-drawn score marks from `/marks/` (circle on 4s and 5s, squiggle on 1s and 2s), and headings that get bolder as they scroll into view. Deleting that block brings back the old look. Light theme only. Every page links it as `/site.css?v=20261126`: after a big style change, bump that date in `index.html`, `archive.html`, `thanks.html` and `build_review_pages.py` so visitors' browsers fetch the new file.

**Never edit the files inside `reviews/`, `toronto/`, `grand-cayman/`, `mississauga/`, `canada/` or `world/` by hand.** They are wiped and rebuilt every time.

## What happens when a new review is added

1. The review is added in the usual three spots (homepage card, homepage JSON-LD, archive list).
2. Those changes are saved to `main`.
3. GitHub runs `.github/workflows/build-review-pages.yml`, which runs the builder and saves the new pages. This takes a minute or two.
4. GitHub Pages publishes everything a few minutes later.

You can also run the builder yourself with `python build_review_pages.py`.

## How the builder decides where a review goes

* Address contains "Cayman" → Grand Cayman.
* Address has a Canadian province code (ON, BC, AB, QC…) → the city before it. Toronto boroughs go to Toronto, Mississauga gets its own page, everything else goes on the Canada page.
* Anything else → World, grouped by the last part of the address (the country).
* No address (online businesses) → still gets its own review page, just not listed on a city page.

## Search titles and descriptions (updated Nov 26, 2026)

* Review page titles show the score so they stand out next to Tripadvisor and Yelp, for example
  "Wilbur's Taco Shop Review, Toronto, ON: 5/5 | MsJAG". `review_title()` tries the longest version first and
  uses the first one that fits in 60 characters. Long Google listing names are cut at the first dash or bar, and
  a city that's already in the business name isn't repeated.
* Review descriptions (`review_description()`) start with the score, label and street, then the start of the review.
  Rating-only reviews get a one-line description instead of "(Rating only - no written review)".
* Neighbourhood pages put restaurants and bars first: their Editor's Picks row only shows restaurants and bars.
* `HOOD_INTROS` holds hand-written openings for neighbourhood pages (Liberty Village so far). Other neighbourhoods use
  the standard opening.
* `STREET_RULES` places Liberty Village streets (Atlantic Ave, Liberty St, Hanna Ave and others) in Liberty Village
  when the address has no postal code.
* Site wording is in JoAnne's voice and avoids her banned words (no "honest", "never", "often"). Her own review text
  is never changed.

## Google data on each page

* Review pages carry a `Review` block (business type, address, rating out of 5, date, author MsJAG) and a `BreadcrumbList`.
* City pages carry a `CollectionPage` with an `ItemList` of the reviews on that page.
* The archive builds its own review data in the browser and now writes dates as `YYYY-MM-DD`.

## Other automation

* `.github/workflows/update-cityevents.yml` runs `build_cityevents.py` daily for the events page. It is separate from the review system.

## Rules

* Light designs only, never dark themes.
* Every page has the footer with the JavaScript copyright year.

## Homepage extras (Nov 26, 2026)

* The big headline is `<h1 class="hero-h">Where to eat in <span class="hero-city">Toronto.</span></h1>` with the keyword sentence under it in `.hero-sub`.
* The 7 newest reviews show in a grid of mixed sizes: card 1 big on the left, cards 2 to 5 small, cards 6 and 7 wide. The order is the page order, so adding a new card at the top keeps working as before.
* A handwritten note can sit on any card: `<span class="hand-note" aria-hidden="true">your note</span>` right after the card's `card-num`. None are in use now (Wilbur's was removed Dec 25, 2026).
* The 9.1M+ and 736 numbers count up when they scroll into view (small script near the copyright year).

## Site clean-up (Dec 2, 2026)

Done with the Gemini frontend design skill as the guide, on every page.

* `site.css` now ends with a "DEC 2026 CLEAN-UP" block (after the 2026 LOOK block). It holds the slim header, the one-line menu (wraps on phones), labels in normal letters instead of spaced-out capitals, and three text sizes: `--text-heading`, `--text-body` (16px) and `--text-sm` (14px). Nothing is smaller than 13px. Delete that block to undo it. Every page links `/site.css?v=20261202`.
* The top strip of stats, the tagline and the big Local Guide badge were removed from every header (homepage, `archive.html`, `thanks.html` and the template in `build_review_pages.py`). The header is one slim row: logo, name, "QR code" button.
* `sitebar.js` (v3) now only adds the small "QR code" button when a header doesn't have one. It no longer adds the big badge.
* `index.html` has `<body class="home">` and a `<style id="home-dec2026">` block right after the `site.css` link with the homepage-only parts (headline size, Google line, review cards). Every rule in it starts with `.home`. Delete that block to go back to the Nov 26 homepage cards.
* Visitor-facing wording says "rating", not "score" (FAQ answers, hosted-visit note, page descriptions, "each rated out of 5"). Class and code names like `score-n` are unchanged. JoAnne's own review text is never changed.
* Review cards: no 01, 02 number tags, the dish label sits under the photo instead of on it, and the date/category line is normal text instead of spaced-out capitals. The markup of the cards did not change, so new cards are added exactly as before.
* Text sizes below the headline: one heading size, 16px body, 14px small. Nothing under 13px. Two fonts only (Bricolage Grotesque and Inter); the handwriting font (Caveat) is no longer loaded on the homepage, and the handwritten note uses the heading font.
* The Local Guide badge above "Who writes these reviews?" is now a plain line under the roles (`.about-guide`).
* Contact form labels are in sentence case ("Full name", "Submit inquiry").
* Right under the headline, `.hero-proof` shows the Local Guide star, "Level 7 Google Local Guide", "360 written reviews · 9.1M+ views on Google Maps" and a "Read my Google reviews →" button. Both link to her Google Maps profile (maps.app.goo.gl/w3JyVs56oL8oc73r7). **When the review count changes, update the 360 here too.**

## Logo and icons

* `toronto-eats-logo.png` is the site logo Google reads (Organization logo).
* `favicon.ico`, `icon-32.png`, `icon-48.png`, `icon-192.png`, `icon-512.png` are the browser-tab icons (round, see-through corners).
* `icon-apple-180.png` is the phone home-screen icon (solid cream, because iPhones turn see-through corners black).
* `share-card.png` (1200×630) is the picture shown when a page is shared, unless the page has its own food photo.
* `tvguide.html` and `cityevents.html` keep their own icons.

## Contact form delivery

The form on the homepage and More Reviews sends to **Web3Forms** first (access key in the page code; Web3Forms keys are public by design). If Web3Forms fails or takes longer than 12 seconds, it tries **FormSubmit** as a backup. Both deliver to the same Gmail. If both fail, the visitor sees a "couldn't be sent, please try again" note and their typed message stays in the form. A Cloudflare Turnstile check (hidden unless needed) and a hidden honeypot box block bots first.

## Editorial policy wording (updated Nov 11, 2026)

The site says "Independent" and "No paid reviews". JoAnne asked (Dec 2, 2026) that it never say "No one can buy a score", and that visitor-facing wording say "rating", not "score". It does not say every visit is self-funded, because
JoAnne accepts invitations to previews and openings. The wording lives in `index.html` (policy quote,
About section, top bar, footer), `archive.html`, `thanks.html`, and the templates in `build_review_pages.py`.

To mark an invited visit, add `"hosted": true` to that review's entry in the `const reviews` list in
`archive.html`. Its review page then shows "Hosted visit: the venue invited me. The rating is my own."
Every other review page shows "Independent review. No payment accepted."

## Review videos (Dec 6, 2026)

* A review can have a video on its own review page (not on the homepage or More Reviews). Add `"video": "/videos/<name>.mp4"` to that review's entry in the `const reviews` list in `archive.html`.
* Videos live in `videos/`. Shrink them first to about 3 to 5 MB (1280px wide, H.264, "faststart") so they work on phones.
* A `.jpg` with the same name next to the video (for example `videos/<name>.jpg`) is used as its cover. Without one, the review photo is the cover.
* The video only downloads when someone taps play (`preload="none"`), so the page loads as fast as before.
* The builder also adds a `VideoObject` block for Google on that review page.
* First one: Mozy's Charcoal.

## Food photo colour rule (Dec 6, 2026)

JoAnne's standing rule: every food photo on the homepage has to match the others in colour temperature, brightness and lighting. Mozy's Charcoal and Matt's Burger Lab are the look to match: clean whites, bright, crisp, strong food colour.

* Before adding any new food photo, run `python tools/match_food_photo.py new.jpg new.jpg` (add a higher brightness like `1.2` for dim photos), then look at it next to the other homepage photos.
* Wilbur's, Scaddabush and North of Brooklyn were corrected this way on Dec 6, 2026. Later that day JoAnne asked for every homepage photo to be corrected, so The Dixon, Mango Tree, Reservoir Lounge and Starfish Point were done too (venue photos get a lighter touch that keeps their mood lighting).
* Every photo on the homepage gets matched. Nightlife and venue photos (stage lights, bars) get a lighter touch: brighten and clean them up, but keep their mood lighting.
* After replacing a photo, delete its copies in `thumbs/` and `hero/` and run the builder, so the small copies get remade from the new photo.

## Holiday video (Dec 8, 2026)

* **Taken down Dec 25, 2026.** The video, caption, bells button and their style lines are out of `index.html`. The files are still in `/holiday/` but no page uses them. The notes below describe how it worked; the code is in the git history just before this change.

* JoAnne's Santa video plays on the homepage under the Local Guide line and above "Latest reviews", with the caption "Santa gives the cookies a 5/5". It plays on its own, with no sound, on a loop.
* It sits between the `<!-- HOLIDAY-VIDEO:START -->` and `<!-- HOLIDAY-VIDEO:END -->` comments in `index.html`. Its style lines start with `.home .holiday-video` in the `home-dec2026` style block.
* Files in `/holiday/`: `santa-480.mp4` (phones, 1.5 MB), `santa-720.mp4` (most computers, 2.9 MB), `santa-1080.mp4` (sharp screens, 5.3 MB) and `santa-poster.webp` (the still shown until the video starts). Her original file was 24 MB.
* The video starts playing as soon as the page opens (no sound, `autoplay`), and pauses when scrolled out of view. Visitors with "reduce motion" or data saver turned on get a play button instead.
* Sleigh bells music (added Dec 8, 2026): `/holiday/sleigh-bells.mp3` (10 min, loops, 7.5 MB, shrunk from her 15.5 MB file). It streams as it plays, so it doesn't slow the page. A small round speaker button (🔊 on, 🔇 off) sits in the bottom left corner of the video. Browsers don't allow sound to start on its own until a visitor taps, clicks or presses a key, so the music tries to play right away and, if the browser blocks it, starts on the visitor's first tap anywhere on the page. If a visitor mutes it, it stays muted only until they leave or reload the page; mute is not remembered, so the bells try again on every visit (changed Dec 9, 2026; the old saved `teBellsMuted` setting is cleared). The music pauses when the visitor switches to another tab and comes back on when they return. Volume is set to 10% (lowered twice on Dec 9, 2026).
* Autoplay (Dec 9, 2026): the video always tries to play on its own, muted, including for visitors with "Reduce motion" or Data Saver turned on. If a device still blocks it (for example an iPhone in Low Power Mode), it keeps trying on every tap, scroll or key press until it plays (iPhones only allow this on a finished tap, so it must not give up after the first touch). It also restarts when the visitor comes back with the Back button or switches back to the tab. The sleigh bells use the same keep-trying rule.
* It hides itself after January 2, 2027. To remove it for good, delete everything between the two comments, the `.holiday-video` style lines and the `/holiday/` folder.

## Two photos on one review (Dec 25, 2026)

* A review has one picture slot. For two photos, colour match each one, then join them side by side into one 1500x993 picture (Stack'd Deli Kitchen was the first).
* On the homepage card, give that picture `class="pair"`. While the card is the big first one, the picture shows nearly whole instead of being cropped tight, and the full review shows under it.
