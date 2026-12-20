import asyncio, os
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"]); pg=await b.new_page(viewport={"width":1280,"height":900})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        await pg.goto("file://"+os.path.abspath("Sound-WOMP.html")); await pg.wait_for_timeout(800)
        await pg.set_input_files("#addFiles",["tests/fixtures/bell.wav","tests/fixtures/drum-roll.mp3"]); await pg.wait_for_timeout(500)
        print(await pg.locator("header h1").inner_text())
        await pg.click("#setBtn"); await pg.wait_for_timeout(200)
        print("tabs:", await pg.locator(".stabs button").all_inner_texts(), "| general visible:", await pg.locator("[data-stpanel=general]").is_visible(), "| storage visible:", await pg.locator("[data-stpanel=storage]").is_visible())
        await pg.click(".stabs button[data-stab=storage]"); await pg.wait_for_timeout(400)
        print("general visible:", await pg.locator("[data-stpanel=general]").is_visible(), "| storage visible:", await pg.locator("[data-stpanel=storage]").is_visible())
        print("live status:", (await pg.locator("#stLive").inner_text()).replace("\n"," | "))
        await pg.screenshot(path="tests/out/v14_storage.png")
        await pg.click("#sClose"); await pg.click("#setBtn"); await pg.wait_for_timeout(200)
        print("reopens on General:", await pg.locator("[data-stpanel=general]").is_visible())
        print("errors", errs); await b.close()
asyncio.run(m())
