# The litetile connector: what works, what doesn't

Found in December 2026. Re-test a gap before working around it: the connector is still being patched, and a fixed gap makes the workaround wrong.

## Order of calls

- `list_sites` first; every other tool takes `siteId`.
- Read before write: `get_site` (languages, plan limits), `get_brand`, `get_settings`, `get_navigation`, `get_page`, and `get_block_schema` before each new block type.
- Deferred tools (`trash_page`, `move_block`, `rename_block`, `copy_block`) need `ToolSearch select:` before the first call.
- The connector cannot publish, create a site, or change the site's default language.

## Media

- Upload: `create_upload_link` (kind image, a file name), then `curl --fail-with-body -H "Authorization: Bearer <link>" --data-binary @<file> https://app.litetile.io/api/mcp/upload`. The answer gives the media id, width and height. Links expire after about 30 minutes, one file each, 5 MB max.
- `set_media_alt` on every upload, in the site's language, and pass the same alt in each block's image field. `check_publish` warns on any empty alt, decorative images and backgrounds included.
- SVG text renders in a fallback font when shown as an image. Upload PNG for any picture with words in it (maps, diagrams).

## Links

| Where | Shape | Works |
|---|---|---|
| Block button, card, stat link | `{"path": "/contact"}` | yes, once the page exists |
| Block link | `{"path": "https://…"}` | yes |
| Block link | `tel:`, `mailto:`, `#x`, `/#x`, `/page#x`, `/page#BlockId` | refused, `unknown_path` |
| Block link | `{"path": "/page", "section": "<blockId>"}` | accepted, section silently dropped (as of Dec 2026) |
| Navigation item | `{"kind": "page", "pageId": …, "section": "<anchor>", "newTab": false}` | yes |
| Navigation | `{"kind": "anchor", "href": "#x"}` | yes |
| Navigation | `{"kind": "phone", "href": "tel:+33…"}` | yes; a bare number is refused `href_not_allowed` |

- The editor's "Link to" (Page + Section) stores the section as the **target block's id**; the page's Markdown copy shows it as `/page#SplitSection-…`, but `get_page`'s outline returns only `{path}`.
- Consequence: re-sending a block's `items` or `actions` through the connector drops sections a person set in the editor. Leave those lists alone, or tell the user which links they must set again.
- Once the gap is patched: link cards to `{path, section: <target block id>}` and check the Markdown copy shows `#<blockId>`.
- Contact details (phone, email) in blocks can't be tap links through the connector. The header (showPhone, mobileAction phone) and the footer contactAction can.

## Blocks

- `add_block` without `afterId` inserts first on the page. `copy_block` without `afterId` too.
- Leaving a field out takes the block's sample content: set every visible field.
- A list field (`items`, `actions`, `features`, `stats`) is replaced whole by `update_block`.
- `rename_block` sets the internal name the editor outline and the Section picker show. Do it right after `add_block`.
- Field limits seen: HeroStatement `indexLine` 60; PhotoCards/FeatureCards `linkLabel` 24; StatsRow `unit` 4. The validation error names the field and the max: shorten and resend.
- `anchor` values must be unique on a page: remove the old block before giving its anchor to a replacement.

## Pages

- `create_page` with `parentId` nests the page; without it, the page sits under the home.
- `trash_page` is reversible (`restore_page`). A live page stays live until a person publishes the removal.
- `check_publish` lists every changed page with its editor `publishUrl`, and the Overview for brand, navigation, media and settings.
- `seo.h1_missing` means the page doesn't open with a hero or PageHeader.

## Locale

- A blank site starts in `en`. Everything the platform writes itself then comes out in English: the hours table (Monday… Closed), the footer hours (Mon–Sat), "Read more" on reviews, and `lang="en"`. Only the dashboard changes the default language: put it in the delivery list every time.
- Pages, navigation and alts are all written with `locale: "en"` until then; that is the site's locale code, not the text language.
