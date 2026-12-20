import asyncio, os, base64
from playwright.async_api import async_playwright
P=os.path.abspath("Sound-WOMP.html")
PNG=base64.b64encode(open("tests/fixtures/icon.png","rb").read()).decode()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required","--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"])
        ctx=await b.new_context(viewport={"width":1300,"height":900})
        await ctx.route("https://www.google.com/**", lambda r: r.fulfill(status=200, content_type="text/html", body="<html>google</html>"))
        await ctx.route("https://img.test/**", lambda r: r.fulfill(status=200, headers={"Access-Control-Allow-Origin":"*"}, content_type="image/png", body=base64.b64decode(PNG)))
        pg=await ctx.new_page()
        await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const e=document.getElementById('starterData'); if(e) e.remove();})")
        errs=[]; pg.on("pageerror",lambda e:errs.append("PAGE "+str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto("file://"+P); await pg.wait_for_timeout(500); await pg.mouse.click(5,600)
        await pg.set_input_files("#addFiles",["tests/fixtures/Applause_sound.wav","tests/fixtures/drum-roll.mp3","tests/fixtures/bell.wav"]); await pg.wait_for_timeout(600)
        tiles=pg.locator("#grid .card[data-id] .tile"); names=lambda: pg.locator("#grid .card[data-id] .nm").all_inner_texts()
        # ctrl+click bell then applause
        await tiles.nth(2).click(modifiers=["Control"]); await tiles.nth(0).click(modifiers=["Control"]); await pg.wait_for_timeout(150)
        print("selected:", await pg.locator(".card.selected .nm").all_inner_texts(), "| bar:", await pg.locator("#selBar").is_visible(), await pg.locator("#selTxt").inner_text(), "| playing:", await pg.locator(".card.playing").count())
        await pg.screenshot(path="tests/out/v11_select.png")
        # drag a selected tile onto the blank tile
        s=await tiles.nth(0).bounding_box(); a=await pg.locator("#grid .card.addcard").bounding_box()
        await pg.mouse.move(s["x"]+s["width"]/2, s["y"]+30); await pg.mouse.down(); await pg.mouse.move(s["x"]+s["width"]/2+15, s["y"]+40, steps=3)
        print("ghost count:", await pg.locator(".ghost .gcount").inner_text(), "| both dimmed:", await pg.locator("#grid .card.dragging").count())
        await pg.mouse.move(a["x"]+a["width"]/2, a["y"]+a["height"]/2, steps=12); await pg.screenshot(path="tests/out/v11_drag.png"); await pg.mouse.up(); await pg.wait_for_timeout(1500)
        print("console:", await pg.locator("#mixDlg").evaluate("d=>d.open"), "| layers:", await pg.locator(".mxctl .mxname").all_inner_texts(), "| selection cleared:", not await pg.locator("#selBar").is_visible())
        await pg.click("#mxSave"); await pg.wait_for_timeout(1000)
        print("cards:", await names())
        # shift-click range, then Esc clears (and does not stop anything)
        tiles=pg.locator("#grid .card[data-id] .tile")
        await tiles.nth(0).click(modifiers=["Control"]); await tiles.nth(2).click(modifiers=["Shift"]); await pg.wait_for_timeout(100)
        print("range selected:", await pg.locator(".card.selected .nm").all_inner_texts())
        await pg.keyboard.press("Escape"); await pg.wait_for_timeout(100)
        print("after Esc:", await pg.locator(".card.selected").count())
        # selection via context menu + Mix selected button
        await tiles.nth(1).click(button="right"); await pg.locator("#ctx .mi", has_text="Select for mixing").click()
        await tiles.nth(2).click(modifiers=["Control"]); await pg.click("#selMix"); await pg.wait_for_timeout(1300)
        print("mix-selected console layers:", await pg.locator(".mxctl .mxname").all_inner_texts()); await pg.click("#mxCancel"); await pg.wait_for_timeout(200)
        # ---- icon picker ----
        await tiles.nth(0).click(button="right"); await pg.locator("#ctx .mi", has_text="Edit tile").click(); await pg.wait_for_timeout(200)
        print("query prefill:", await pg.locator("#eImgQuery").input_value())
        async with ctx.expect_page() as np:
            await pg.click("#eGoogle")
        gp=await np.value; print("google tab:", gp.url); await gp.close()
        # paste an image (as if Copy image in Google)
        await pg.evaluate("""async(b64)=>{ const bytes=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)); const dt=new DataTransfer(); dt.items.add(new File([bytes],'image.png',{type:'image/png'}));
            document.querySelector('#clipDlg').dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt,bubbles:true,cancelable:true})); }""", PNG); await pg.wait_for_timeout(600)
        print("paste -> preview img:", await pg.locator("#eIconPrev img").count())
        await pg.click("#eImgClear"); print("cleared:", await pg.locator("#eIconPrev img").count())
        # image address
        await pg.fill("#eImgUrl","https://img.test/trombone.png"); await pg.click("#eImgUrlUse"); await pg.wait_for_timeout(700)
        src=await pg.locator("#eIconPrev img").get_attribute("src"); print("url -> saved copy:", src[:22])
        await pg.click("#eImgClear")
        # drag an image from a web page (html with <img src>) onto the dialog
        await pg.evaluate("""()=>{ const dt=new DataTransfer(); dt.setData('text/html','<img src="https://img.test/drag.png">'); dt.setData('text/uri-list','https://www.google.com/imgres?x=1');
            const el=document.querySelector('#eIconDrop'); for (const t of ['dragenter','dragover','drop']) el.dispatchEvent(new DragEvent(t,{dataTransfer:dt,bubbles:true,cancelable:true})); }""")
        await pg.wait_for_timeout(700); print("drag from page -> img:", await pg.locator("#eIconPrev img").count())
        await pg.screenshot(path="tests/out/v11_editor.png")
        await pg.click("#eSave"); await pg.wait_for_timeout(300)
        print("tile has image icon:", await pg.locator("#grid .card[data-id]").first.locator("img.ico").count())
        print("errors", errs); await b.close()
asyncio.run(main())
