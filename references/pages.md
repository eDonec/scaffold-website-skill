# Pages, SEO and the legal notice

## The page set

Four or five pages. One page per thing a visitor comes for. More pages than the material fills make a site thinner, not bigger; a one-pager hides the services and the work.

| Page | Path | Opens with | Then |
|---|---|---|---|
| Home (Accueil) | `/` | The hero chosen in blocks.md | Services as PhotoCards linking to their sections, other services as cards, how they work (ProcessSteps), reviews (ReviewGrid + link to the Google profile), service area, ContactBand |
| Services (Prestations) | `/services` (`/prestations`) | PageHeader with one button to Contact | One section per service, each a different block (blocks.md), the method, CtaBand |
| Work (Réalisations) | `/work` (`/realisations`) | HeroGallery of the job photos with short captions | StatsRow of real figures, ReviewSpotlight, CtaBand |
| Contact | `/contact` | PageHeader (on the hero texture works well) | ContactDetails with hours, FaqList, service area |
| Legal notice (Mentions légales) | `/legal` (`/mentions-legales`) | PageHeader | TextBlock from the template below; footer legal link only, `noIndex: true` |

- Name pages and paths in the business's language and trade vocabulary (a salon has "Treatments" or "Prices", not "Services", if that is what they say). French names are shown in brackets above.
- A fifth content page only when the material fills it: an About page with a real story and a photo of the person, a Prices page with real prices (PriceList, never invented prices).
- Every page ends with a way to get in touch.
- Header: one item per page, a submenu on the services item listing its sections (`{kind: page, pageId, section: <anchor>}`), the action "Demander un devis" (or the trade's equivalent) to Contact. Phone shown as text, mobile action phone.
- Footer: logo and one-line description, a "Le site" group linking every page, Mentions légales under legal, copyright, contact action calling the phone.

## SEO and sharing, on every page

`update_page_settings` with:

```json
{"seo": {
  "searchTitle": "<what> à <city> | <business>",
  "description": "<what they do, where, one proof, the call to action>. 150-160 characters.",
  "og": {"title": "<person or business>, <trade> à <city>",
         "description": "<one or two sentences>",
         "image": "<OG image media id from the brand book>",
         "siteName": "<business name>",
         "card": "summary_large_image"},
  "noIndex": false}}
```

- `searchTitle` at most 60 characters, each page different, the trade and city first.
- Only facts in descriptions; the rating only if it comes from the profile.
- Every page opens with a hero or PageHeader, so it has an H1.
- Business profile in `update_settings`: kind `localBusiness`, locality, region, country, hours from the profile, phone in national format ("06 39 98 12 34"), email.

## Legal notice template (France: mentions légales)

Fill what the sources give; leave `[à compléter]` for the rest, and list those in the delivery.

```
Éditeur du site
- <Business name>, <trade>
- Forme juridique : [à compléter]
- SIRET : [à compléter]
- Adresse : [à compléter]
- Téléphone : <phone>
- E-mail : <email>
- Directeur de la publication : <owner name>

Hébergement
Site créé avec litetile et hébergé par DONEC SARL (eDonec), 15 Abdelhamid Ibn Badis, Alain Savary, le Belvédère, Tunis 1002, Tunisie. Serveurs : Hetzner Online GmbH, Industriestr. 25, 91710 Gunzenhausen, Allemagne. Diffusion : Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, États-Unis.

Données personnelles
Ce site ne dépose aucun cookie de mesure d'audience et ne collecte aucune donnée par formulaire. Les informations que vous transmettez par téléphone ou par e-mail servent uniquement à établir votre devis. Pour y accéder, les corriger ou les faire supprimer, écrivez à <email>.
```

- A SIRET or address from a directory (PagesJaunes, Societe.com) is not confirmed: leave the placeholder and list it for the business to confirm.
- If the site later embeds a form or booking tool, the data paragraph must change.
