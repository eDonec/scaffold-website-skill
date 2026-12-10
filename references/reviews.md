# Google Business Profile and reviews

## Find the profile

- Search the business name, trade and city. Directories (PagesJaunes, Yakasaider, Cylex, Star of Service) often repeat the Google rating and hours and link the place id.
- `python scripts/gmaps_profile.py "<maps place url or search text>" <out dir> --hl fr` opens Google Maps headless, refuses cookies, and saves the profile name, rating and address with screenshots. It confirms the profile exists and gives the rating.
- What the profile gives you: exact name, category, rating, review count, hours, phone. Hours and rating go into the business profile settings and the copy; a directory's hours are unconfirmed until the profile or the business confirms them.

## Read the reviews

Google Maps hides review texts from a browser that isn't signed in ("affichage limité"). Two ways in:
1. The user's Chrome through the Claude in Chrome extension: load its tools in one ToolSearch call, open the profile's reviews in a new tab, read them with get_page_text.
2. Ask the user to open the profile and paste the reviews into the chat. Say exactly what to copy: author, stars, date, text.

Never use review text found only on a directory without author and date. Never write or paraphrase a review.

## Choose and show

- Count them: average and count must match the profile. Include low ratings in the count; don't show them.
- Show reviews whose text is complete. Pasted text ending in "… More" (or "… Plus") is cut: skip it, or cut it at the end of a full sentence before the cut.
- Quote exactly, typos included; join line breaks with ". " only where the author broke a line.
- Author: first name plus the initial of the last name ("Camille R."), even if the profile shows the full name.
- Date: the visit month when given ("mars 2025"); otherwise leave it empty rather than convert "2 years ago".
- `source: "google"` on every card, `ratingAverage` and `ratingCount` from the profile on the ReviewGrid, and a button to the profile: `https://www.google.com/maps/place/?q=place_id:<place id>`.
- Home: ReviewGrid of 6 recent reviews (two rows of three). One ReviewSpotlight elsewhere for the review that tells a story. Put the rating in the hero's index line when it is good ("4,8/5 sur Google").
