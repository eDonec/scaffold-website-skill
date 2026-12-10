---
name: scaffold-website
description: Scaffolds a complete multi-page website in litetile for an existing business, from whatever it already has - an old website, its photos, its Google Business Profile and reviews, and a brand book - through the litetile MCP connector. The output is a finished site of four or five pages (home, services, work, contact, legal notice) built only from the business's own facts, with a hero and section blocks chosen from the material that exists, every block named, every image described, every page's SEO and share preview filled, and no publish warnings. The skill then critiques its own site against a checklist and fixes it before handing it over. Use it WHENEVER the user asks to build, scaffold, rebuild, redo or migrate a website in litetile for a business, to "turn this old site into a litetile site", to build a site from a brand book, or to review or fix a site built this way.
---

# Scaffold a website

Turns what a business already has into a multi-page litetile site that is ready to publish: its real photos, real reviews, real hours, its brand, every SEO and share field filled, zero publish warnings. Two passes, always: **build**, then **critique and fix** against [references/checklist.md](references/checklist.md).

## Outcome

- A litetile site with a home page, a services page (named in the trade's own word), a work page, a contact page, and a legal notice linked from the footer. Four or five pages by default; more only when the material fills them.
- Every page: its own opening block, an H1, an SEO title and description, an OG title, description, image, site name and card.
- Every block carries a descriptive internal name.
- `check_publish` answers no failures and no warnings.
- A short notes file next to the sources: what was used, the block map, what needs confirming, connector gaps hit.
- Nothing published. The connector can't publish; a person does.

## Before you start

Settle only what the request leaves open:
- **The site.** The litetile site already exists and the connector reaches it. Find it with `list_sites` (by name or address) and build into it.
- **The material.** The business's current website, if any. A brand book from the `brand-book` skill, or make one first (proportionate: wordmark, colours, type, voice, a few icons). The brand book folder holds `facts.md`, the single list of what the site may claim. Without a brand book, write `facts.md` yourself in step 1.
- **Language.** The business's language. Copy, alts, block names and SEO are all in it.

Then work without further questions, except for the reviews (see step 3).

## Workflow

1. **Facts and scope.** Read `facts.md`. If there is none, gather it first: the old site's text, services, area, phone, email, hours, years in trade, photo captions, each with its source. If the business relies on something litetile can't do (a shop with prices and checkout, online ordering, client logins, on-site payments), say so before building. A booking or form tool that embeds as an iframe is fine.
2. **Photos.** Download every image from the old site into a fresh scratch folder and run `python scripts/image_sheet.py <img dir> <out.png>`. Look at the sheet. Sort each image: the business's own photos (usable), stock or clip-art (never), photos with a phone number or caption burned in (leave out). Note each usable photo's pixel size: it decides which blocks can show it (see [references/blocks.md](references/blocks.md)).
3. **Google Business Profile and reviews.** Established local businesses usually have one. Follow [references/reviews.md](references/reviews.md). Reviews can't be read from a signed-out browser: get them through the user's browser, or ask the user to paste them. Never write a review, a rating or a count you did not see.
4. **Plan.** Write the page list and, per page, the opening block and the sections, from [references/pages.md](references/pages.md) and [references/blocks.md](references/blocks.md). Choose the home hero from the material you actually have. Check the plan against the variety rules: no two consecutive sections of the same block type, and each page opens differently.
5. **Site setup.** Read before writing: `get_site`, `get_brand`, `get_settings`, `get_navigation`.
   - `update_brand` from the brand book tokens (colours, fonts, radius, heading weight, button shape); upload the logo SVGs and favicon.
   - `update_settings`: business name, business profile (kind, locality, region, country, hours, phone in national format, email), brief.
   - Upload photos with `create_upload_link` and `curl --data-binary` (bytes never pass through the chat), then `set_media_alt` on each one.
   - Make on-brand extras the site needs: icon tiles (`scripts/icon_tiles.py`) for services without a photo, a hero background (`scripts/hero_texture.py`) only when the hero is type-led. Upload and alt them the same way.
6. **Pages.** `create_page` for each page under the home. For each block: `get_block_schema` first, `add_block` with every visible field set, then `rename_block` straight away with a name that says what it shows ("Service area: Lyon and region", never "Split section"). Screenshot each page (`get_preview_screenshot`, every part) and fix what looks wrong before moving on.
7. **Links and navigation.** Buttons and cards link to pages (`/contact`), and to a section of another page when the card is about one section. Header: one item per page, a submenu of sections for the services page, one action to Contact. Footer: a group linking every page, the legal notice under legal, a phone contact action. See [references/connector.md](references/connector.md) for the link shapes that work.
8. **SEO, sharing, legal.** On every page `update_page_settings`: searchTitle (60 characters at most), description, og title, description, image (the brand book's OG image), siteName, card `summary_large_image`. Legal notice from the template in [references/pages.md](references/pages.md), `noIndex: true`, placeholders for what the sources don't give.
9. **Verify.** `check_publish` until it shows no warnings. Screenshot every page at 1280 and 375. Re-read every sentence against `facts.md`.
10. **Critique and fix.** Run [references/checklist.md](references/checklist.md) as a hostile reviewer. Fix, re-verify.
11. **Deliver.** See Delivery. Append what this site taught to the notes file and, when it is general, to this skill's references.

## Rules that hold throughout

- **Only the business's facts.** No invented services, numbers, certifications, guarantees, response times, material qualities or customer quotes. A descriptive sentence ("smooth satin finish") is a claim too. When a card needs text and the sources give only a name, use the name alone or a list item.
- **Real reviews only**, quoted as written (typos included), author as first name plus initial, date as the visit month when given. The average and count come from the profile.
- **Made for this business.** The home hero is chosen from the material (photo, carousel, video, photo row, mosaic, or type on a pattern when photos are weak). A pattern is an option, not the default. Never a cartoonish drawn illustration as the hero. Two sites built with this skill should not look alike.
- **Vary sections.** Three services are not three copies of one block. See the variety rules in [references/blocks.md](references/blocks.md).
- **Name every block** at creation. The editor's Section picker lists blocks by name.
- **Don't break section links.** A section link targets the block's id. Restyle a linked block in place rather than replacing it; if you must replace it, re-point every link to it in the same pass.
- **Never rewrite a list that carries section links set in the editor** while the connector drops sections on write (see connector.md): it wipes them.
- **Photos stay the business's.** Use them only on its own site.
- **Ask before removing what a person made.** Trash (not delete) pages when the plan changes; the trash keeps them.
- **No secrets in chat.** Upload links are one-shot and short-lived; never ask the user for passwords or keys.

## Delivery

Report in this order:
1. The pages and what each opens with, in one table.
2. Where the real material went: which photos, which reviews, the rating and count, the hours.
3. What a person must do in the dashboard: switch the site language if it isn't the business's (the connector can't, and an `en` site shows "Monday", "Read more" and `lang="en"`), publish each page from its editor link, publish the site-wide items from the Overview.
4. What to confirm with the business: legal form, registration number, address for the legal notice, anything taken from a directory rather than its own site or profile.
5. Connector gaps hit this time, if new.
Give the editor link of each changed page and the Overview link from `check_publish`.

## Scripts

In `scripts/`, run with a Python that has Pillow and Playwright:
- `image_sheet.py <dir> <out.png> [--min 150]` contact sheet with index, file name and pixel size of every image.
- `icon_tiles.py <icon.svg>... --out <dir> --tile <hex> --stroke <hex> [--size 96] [--radius 0]` puts 24-px stroke icons from the brand book on square tiles for FeatureCards avatar markers.
- `hero_texture.py <out.svg> --base <hex> --line <hex> --band <hex> --accent <hex> [--spacing 64]` a dark background with faint diagonal lines and the accent kept to the bottom-right corner, so it never runs under text or buttons.
- `gmaps_profile.py "<place url or search>" <out dir> [--hl fr]` reads the public profile header (name, rating, category, phone) and screenshots it. Review texts need a signed-in browser.

## Gotchas

See [references/connector.md](references/connector.md) for the full list. The ones that cost the most time:
- Block link `path` takes `/page` or `https://…` only. `tel:`, `mailto:`, `#anchor` and `/page#section` are refused; a `section` key is accepted and silently dropped. Navigation links do take `section`.
- A page without a hero or PageHeader first has no H1 and `check_publish` warns `seo.h1_missing`.
- Fields have short limits: HeroStatement `indexLine` 60, card `linkLabel` 24, stat `unit` 4. The error names the field and the max.
- `add_block` without `afterId` puts the block first. Pass `afterId`, or `move_block` after.
- Small photos (500-600 px) blur in tall or edge-to-edge frames. Use landscape or square aspects and half-width layouts.
