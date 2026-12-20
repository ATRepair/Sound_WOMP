import asyncio, os
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1280,"height":760})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("file://"+os.path.abspath("Sound-WOMP.html")); await pg.wait_for_timeout(400)
        await pg.set_input_files("#addFiles",["tests/fixtures/Applause_sound.wav","tests/fixtures/drum-roll.mp3","tests/fixtures/bell.wav"]); await pg.wait_for_timeout(500)
        # image icon on 2nd, sizes S on 3rd, L on 1st
        await pg.locator("#grid .card[data-id] .tile").nth(1).click(button="right"); await pg.locator("#ctx .mi", has_text="Edit tile").click()
        await pg.set_input_files("#imgFile","tests/fixtures/icon.png"); await pg.wait_for_timeout(300); await pg.click("#eSave")
        await pg.locator("#grid .card[data-id] .tile").nth(2).click(button="right"); await pg.locator("#ctx .mi", has_text="Small").click(); await pg.keyboard.press("Escape"); await pg.mouse.click(5,700)
        await pg.locator("#grid .card[data-id] .tile").nth(0).click(button="right"); await pg.locator("#ctx .mi", has_text="Large").click(); await pg.keyboard.press("Escape"); await pg.mouse.click(5,700)
        order=await pg.locator("header > *").evaluate_all("els=>els.map(e=>(e.id||e.className||e.tagName)+':'+Math.round(e.getBoundingClientRect().width))")
        print("header order 1280:", order)
        await pg.screenshot(path="tests/out/v9_1280.png")
        for w in (900,620):
            await pg.set_viewport_size({"width":w,"height":760}); await pg.wait_for_timeout(200)
            lw=await pg.eval_on_selector("#mLive","e=>Math.round(e.getBoundingClientRect().width)"); dw=await pg.eval_on_selector("#mDead","e=>Math.round(e.getBoundingClientRect().width)")
            hh=await pg.eval_on_selector("header","e=>Math.round(e.getBoundingClientRect().height)")
            ov=await pg.evaluate("document.documentElement.scrollWidth > innerWidth")
            print(f"width {w}: LIVE {lw}px DEAD {dw}px header height {hh} overflow {ov}")
            await pg.screenshot(path=f"tests/out/v9_{w}.png")
        print("errors", errs); await b.close()
asyncio.run(m())
