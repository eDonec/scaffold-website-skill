import argparse
import asyncio
import json
import os
import sys
import urllib.parse

from playwright.async_api import async_playwright

REJECT = ["Tout refuser", "Reject all", "Alle ablehnen", "Rechazar todo"]


def target(q, hl):
    if q.startswith("http"):
        sep = "&" if "?" in q else "?"
        return f"{q}{sep}hl={hl}"
    return f"https://www.google.com/maps/search/{urllib.parse.quote(q)}?hl={hl}"


async def run(q, out, hl):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(locale=f"{hl}-{hl.upper()}", viewport={"width": 1280, "height": 900})
        await pg.goto(target(q, hl), wait_until="domcontentloaded")
        await pg.wait_for_timeout(3000)
        for label in REJECT:
            btn = pg.get_by_role("button", name=label)
            if await btn.count():
                await btn.first.click()
                await pg.wait_for_timeout(4000)
                break
        first = pg.locator("a.hfpxzc")
        if await first.count():
            await first.first.click()
            await pg.wait_for_timeout(4000)
        await pg.screenshot(path=os.path.join(out, "profile.png"))
        head = await pg.evaluate("""() => ({
            name: document.querySelector('h1')?.innerText || '',
            rating: document.querySelector('div.F7nice')?.innerText || '',
            category: document.querySelector('button.DkEaL')?.innerText || '',
            address: document.querySelector('button[data-item-id="address"]')?.innerText || '',
            phone: document.querySelector('button[data-item-id^="phone"]')?.innerText || '',
            url: location.href
        })""")
        head = {k: "".join(c for c in v if not 0xE000 <= ord(c) <= 0xF8FF).strip() for k, v in head.items()}
        with open(os.path.join(out, "profile.json"), "w", encoding="utf-8") as f:
            json.dump(head, f, ensure_ascii=False, indent=1)
        print(json.dumps(head, ensure_ascii=False, indent=1))
        await b.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("out")
    ap.add_argument("--hl", default="fr")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    asyncio.run(run(a.query, a.out, a.hl))


if __name__ == "__main__":
    main()
