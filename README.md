# scaffold-website

A Claude Code skill that scaffolds a complete multi-page website in [litetile](https://www.litetile.io) for an existing business, from whatever it already has: an old website, its photos, its Google Business Profile and reviews, and a brand book. It works through the litetile MCP connector, into a site that already exists.

The output is a finished site:

- four or five pages (home, services, work, contact, legal notice), each opening differently
- built only from the business's own facts: its services, area, hours, photos and real Google reviews, never invented ones
- a hero chosen from the material that exists (a photo, a carousel, a video, a photo row, or type on a brand pattern), and services shown with varied blocks, one per service, so the site looks made for this business
- every block named, every image described, every page with its search title, description and share preview, and no publish warnings

The skill then critiques its own site against a checklist and fixes what it finds before handing it over. It doesn't publish: a person reviews the site and publishes it.

It works best after the [brand-book](https://github.com/eDonec/brand-book-skill) skill, whose `facts.md`, tokens, logo, icons and share image it uses.

## Install

Clone the repository into your Claude Code skills folder:

```
git clone https://github.com/eDonec/scaffold-website-skill.git ~/.claude/skills/scaffold-website
```

Claude Code picks the skill up on the next session. Ask it to build, rebuild or migrate a business's website in litetile.

## Requirements

- **The litetile connector** added to Claude, with access to the site to build.
- **Python 3** with Pillow and Playwright, for the scripts:

  ```
  python -m venv venv
  venv/Scripts/python -m pip install pillow playwright
  venv/Scripts/python -m playwright install chromium
  ```

  On macOS and Linux the interpreter is `venv/bin/python`.

- **curl**, to upload images through the connector's one-time upload links.
- Reading Google reviews needs a signed-in browser (Claude in Chrome) or the reviews pasted into the chat: Google Maps hides review texts from a signed-out browser.

## Layout

| Path | What |
|---|---|
| `SKILL.md` | the workflow, the rules that hold throughout, delivery and gotchas |
| `references/blocks.md` | choosing the hero from the material, one block per service, photo sizes, proof and contact blocks |
| `references/pages.md` | the page set, menus, SEO and share fields, the French legal notice template |
| `references/reviews.md` | finding the Google profile, reading reviews, choosing and quoting them |
| `references/connector.md` | what the litetile connector accepts and refuses: links, sections, media, field limits, locale |
| `references/checklist.md` | what done means, run as a hostile review |
| `scripts/image_sheet.py` | contact sheet of a site's images with their pixel sizes |
| `scripts/icon_tiles.py` | puts stroke icons on brand-coloured tiles for card markers |
| `scripts/hero_texture.py` | a dark hero background with faint lines and the accent kept to one corner |
| `scripts/gmaps_profile.py` | reads a Google Business Profile's name, rating, category and phone |

## Notes

- A site carries a real business's name, photos and reviews. Use its photos only on its own site, and leave publishing to the business.
- `references/connector.md` records connector gaps as found in December 2026. Re-test a gap before working around it.

## License

MIT. See [LICENSE](LICENSE).
