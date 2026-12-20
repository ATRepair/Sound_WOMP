import asyncio, os, json
from playwright.async_api import async_playwright
P=os.path.abspath("Sound-WOMP.html")
WAV=open("tests/fixtures/bell.wav","rb").read()
CORS={"Access-Control-Allow-Origin":"*","Access-Control-Allow-Headers":"*","Access-Control-Allow-Methods":"*"}
OVRES={"results":[
 {"id":"a1","title":"Sad Trombone Wah Wah","url":"https://cdn.test/a1.wav","creator":"joe","license":"cc0","license_version":"1.0","foreign_landing_url":"https://freesound.test/a1","duration":2500,"tags":[{"name":"trombone"},{"name":"fail"}],"source":"freesound","filetype":"wav"},
 {"id":"a2","title":"fail horn","url":"https://nocors.test/a2.wav","creator":"ann","license":"by","license_version":"4.0","foreign_landing_url":"https://freesound.test/a2","duration":1800,"tags":[],"source":"freesound","filetype":"wav"}]}
calls={"ov":0}
async def ov(route):
    calls["ov"]+=1; await route.fulfill(status=200, headers=CORS, content_type="application/json", body=json.dumps(OVRES))
PASTE = """t=>{ const dt=new DataTransfer(); dt.setData('text/plain', t); document.body.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt, bubbles:true})); }"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx=await b.new_context(viewport={"width":1280,"height":900})
        await ctx.route("https://api.openverse.org/**", ov)
        await ctx.route("https://cdn.test/**", lambda r: r.fulfill(status=200, headers=CORS, content_type="audio/wav", body=WAV))
        await ctx.route("https://nocors.test/**", lambda r: r.abort())
        pg=await ctx.new_page()
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        await pg.goto("file://"+P); await pg.wait_for_timeout(500)
        # Find tab: free Openverse search
        await pg.click("#vFind"); await pg.fill("#fQuery","sad trombone fail"); await pg.click("#fQuick"); await pg.wait_for_timeout(1500)
        cards = await pg.locator(".fcard .fname").all_inner_texts()
        print("openverse calls", calls["ov"], "| cards:", cards, "| icons:", await pg.locator(".fcard .ficon").all_inner_texts())
        assert calls["ov"]>=1 and len(cards)==2
        await pg.locator("[data-fprev='0']").click(); await pg.wait_for_timeout(300)
        print("preview playing card:", await pg.locator(".fcard.playing").count())
        await pg.screenshot(path="tests/out/v7_find.png")
        await pg.locator("[data-fadd='0']").click(); await pg.wait_for_timeout(800)
        await pg.locator("[data-fadd='1']").click(); await pg.wait_for_timeout(800)
        print("after add:", await pg.locator(".fcard [data-fadd]").all_inner_texts(), "| note:", await pg.locator(".fnote").all_inner_texts())
        print("record-instead buttons:", await pg.locator("[data-fcap]").count())
        await pg.screenshot(path="tests/out/v7_find_added.png")
        await pg.click("#vBoard"); await pg.wait_for_timeout(200)
        board = await pg.locator("#grid .card[data-id] .nm").all_inner_texts()
        print("board:", board); assert any("Trombone" in n for n in board)
        await pg.locator("#grid .card[data-id] .tile").first.click(button="right"); await pg.locator("#ctx .mi", has_text="Edit tile").click()
        print("credit:", await pg.locator("#eCredit").inner_text()); await pg.click("#eCancel")
        # The add menu no longer offers "web address"
        await pg.locator(".card.addcard .tile").click(); await pg.wait_for_timeout(150)
        menu = await pg.locator("#ctx .mi").all_inner_texts(); print("add menu:", menu)
        assert not any("web address" in m for m in menu); await pg.keyboard.press("Escape")
        # Pasting a YouTube link still opens the capture flow
        await pg.mouse.click(5,600); await pg.evaluate(PASTE, "https://www.youtube.com/watch?v=CQeezCdF4mk"); await pg.wait_for_timeout(300)
        await pg.fill("#uName","Trombone Womp")
        print("url hint:", await pg.locator("#uStatus").inner_text(), "| button:", await pg.locator("#uAdd").inner_text())
        await pg.click("#uAdd"); await pg.wait_for_timeout(300)
        print("view rec:", await pg.locator("#recView").is_visible(), "| src:", await pg.locator("#rSrc").input_value(), "| guide:", await pg.locator("#capGuide").is_visible())
        await pg.screenshot(path="tests/out/v7_capture.png")
        # A blocked direct link shows options instead of an error
        await pg.click("#capCancel"); await pg.click("#vBoard"); await pg.mouse.click(5,600)
        await pg.evaluate(PASTE, "https://nocors.test/horn.mp3"); await pg.wait_for_timeout(200)
        await pg.click("#uAdd"); await pg.wait_for_timeout(600)
        print("blocked msg:", await pg.locator("#uStatus").inner_text(), "| actions:", await pg.locator("#uActions button").all_inner_texts())
        await pg.screenshot(path="tests/out/v7_blocked.png")
        print("errors", errs)
        await b.close()
asyncio.run(main())
