# Choosing blocks

Pick a block by its purpose and by the material you really have, never by habit. Read `list_block_types` once per session: the catalogue grows.

## The home hero: chosen from the material

| Material you have | Hero | Notes |
|---|---|---|
| One strong photo, 1600 px wide or more | HeroCover | Full background; overlay `dark` and light text if the photo is busy. |
| One good photo, 600-1200 px | Hero (split), `imageSize` medium, landscape | The photo stays half width, so it stays sharp. |
| Three or more strong photos of equal weight | HeroCarousel | Only when each slide holds up alone. |
| Raw video footage that is easy to get (their own clips, a reel) | HeroCover or HeroCarousel with a video slide | Short, silent, no text burned in. Set a poster. |
| Several small job photos (around 500 px) | HeroGallery (a scrolling row with captions) or HeroMosaic | Many small photos read as proof of work. |
| Two photos: a place and a detail | HeroCollage | |
| Weak, tiny or no photos | HeroStatement on a brand background | Type leads. Background from `scripts/hero_texture.py`: the motif kept to one corner, never under text or buttons. |

- Never a cartoonish drawn illustration as the hero image.
- On a dark hero the main button is the accent colour (`appearance: "secondary"` when the brand's second colour is the accent); the brand colour disappears on its own dark shade. The second button is `outline-light`.
- The HeroStatement title takes two runs: the plain statement, then a second line in italic, which `emphasis: "accent"` colours.
- Inner pages open with something lighter than the home: PageHeader (plain, muted, or on the hero texture), HeroGallery, or a ReviewSpotlight-led page. Each page of one site opens differently.

## Services: one section each, no two alike

When a services page has three or more services, give each its own block type, picked by the photos it has:

| Service has | Block |
|---|---|
| Two photos (inside / outside, before / during) | FeatureRows, alternating sides |
| One photo and a few sub-services | FeatureBento: the photo in the featured cell, sub-services in the small cells |
| One photo and four to six points | SplitSection with `features` (icon + title + text); on the dark background for contrast |
| No photo, a list of techniques | FeatureList, `layout: tiles`, heading `side` |
| One photo, short text | SplitSection with `imageFrame: bleed`, `split: media-wide` |
| Before and after photos of the same spot | BeforeAfter |

- No two consecutive sections of the same block type.
- Alternate backgrounds (surface, muted, secondary) so sections separate without rules.
- If the home page sends visitors to one of these sections, keep that block's id stable (see connector.md).

## Photos

- Each photo that shows a different service: PhotoCards on the home page (one service per card), not a gallery.
- Services without a photo: FeatureCards with `marker: avatar` and an icon tile image (`scripts/icon_tiles.py`), or FeatureList tiles. litetile's icon set has no trade icons; the brand book's do.
- Photo shape by size: around 500 px wide stays in `landscape` or `square` at half width or in a three-column grid. `photo` (tall) aspect and edge-to-edge frames blur them. GalleryMosaic stretches one photo full width: avoid it for small photos.
- Leave out photos with a phone number or caption printed on them, and stock pictures.

## Proof

- Reviews: ReviewGrid (3 to 9, with the profile's average and count) on the home page; ReviewSpotlight for the one review that tells a story (for example a job someone else botched and this business fixed). See reviews.md.
- Real figures only: StatsRow for years in trade, Google rating, review count. Footnote names the source.
- No separate reviews page by default: the user judged it added nothing. Reviews live on the home page and next to the work.

## Contact

- Contact page: ContactDetails with a `kind: hours` detail (draws the hours table from the business profile), then FaqList of three or four questions answered from the facts (is the quote free, what jobs, which area, how the home is protected), then the service area.
- End of other pages: CtaBand (split layout, dark background, accent button) or ContactBand on the home.
- CtaContact pulls phone, email and hours from the profile when the band should stay short.

## Every block

- Set every visible field; leaving one out shows sample content.
- Rename it right away in the site's language, after what it shows.
- Give it an `anchor` when a menu item or card will point to it.
