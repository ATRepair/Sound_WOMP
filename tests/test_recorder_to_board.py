import asyncio, os
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"]); pg=await b.new_page(viewport={"width":1300,"height":900})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        await pg.goto("file://"+os.path.abspath("Sound-WOMP.html")); await pg.wait_for_timeout(800)
        await pg.click("#vRec"); await pg.select_option("#rSrc","input"); await pg.click("#recBtn"); await pg.wait_for_timeout(1500); await pg.click("#recBtn"); await pg.wait_for_timeout(1200)
        await pg.fill("#aeName","Saved from recorder")
        await pg.locator("#aeCats input").nth(0).uncheck(); await pg.locator("#aeCats label", has_text="Machines").locator("input").check()
        await pg.click("#aeSaveNew"); await pg.wait_for_timeout(500)
        print("board visible:", await pg.locator("#boardView").is_visible(), "| recorder hidden:", not await pg.locator("#recView").is_visible(), "| tab:", await pg.locator(".tab.active").inner_text(), "| Board button on:", "on" in (await pg.get_attribute("#vBoard","class") or ""))
        print("new tile flashing:", await pg.locator(".card.flash .nm").all_inner_texts(), "| toast:", await pg.locator("#toast").inner_text())
        print("errors", errs); await b.close()
asyncio.run(m())
