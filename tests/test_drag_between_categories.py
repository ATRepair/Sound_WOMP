import asyncio, os
from playwright.async_api import async_playwright
P=os.path.abspath("Sound-WOMP.html")
STATE="async()=>{ const r=indexedDB.open('meeting-soundboard',2); const db=await new Promise(x=>r.onsuccess=()=>x(r.result)); const s=await new Promise(x=>{ const q=db.transaction('kv').objectStore('kv').get('state'); q.onsuccess=()=>x(q.result); }); const out={}; s.cats.forEach(c=>{ const l=c.items.map(id=>s.clips.find(x=>x.id===id)).filter(x=>x&&x.cats.includes(c.id)).map(x=>x.name); if(l.length) out[c.name]=l; }); return out; }"
async def drag(pg, src_box, dst_xy, ctrl=False, hold=0):
    await pg.mouse.move(src_box["x"]+src_box["width"]/2, src_box["y"]+30); await pg.mouse.down()
    await pg.mouse.move(src_box["x"]+src_box["width"]/2+15, src_box["y"]+40, steps=3)
    if ctrl: await pg.keyboard.down("Control")
    await pg.mouse.move(dst_xy[0], dst_xy[1], steps=10)
    if hold: await pg.wait_for_timeout(hold); await pg.mouse.move(dst_xy[0]+2, dst_xy[1]+1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"]); pg=await b.new_page(viewport={"width":1300,"height":900})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        await pg.goto("file://"+P); await pg.wait_for_timeout(800); await pg.mouse.click(5,600)
        await pg.set_input_files("#addFiles",["tests/fixtures/Applause_sound.wav","tests/fixtures/drum-roll.mp3","tests/fixtures/bell.wav","tests/fixtures/icon.png"]); await pg.wait_for_timeout(600)
        tiles=lambda: pg.locator("#grid .card[data-id] .tile")
        tab=lambda name: pg.locator(f".tab[data-cat]", has_text=name)
        # 1) drop on a tab = move
        tb=await tab("Machines").bounding_box(); await drag(pg, await tiles().nth(2).bounding_box(), (tb["x"]+tb["width"]/2, tb["y"]+tb["height"]/2))
        print("label:", await pg.locator("#dragLabel").inner_text()); await pg.mouse.up(); await pg.wait_for_timeout(300)
        print("1 move:", await pg.evaluate(STATE), "| toast:", await pg.locator("#toast").inner_text())
        # 2) Ctrl + drop on a tab = copy
        tb=await tab("Animal Sounds").bounding_box(); await drag(pg, await tiles().nth(0).bounding_box(), (tb["x"]+tb["width"]/2, tb["y"]+tb["height"]/2), ctrl=True)
        print("label:", await pg.locator("#dragLabel").inner_text()); await pg.mouse.up(); await pg.keyboard.up("Control"); await pg.wait_for_timeout(300)
        print("2 copy:", await pg.evaluate(STATE))
        # 3) hover a tab to flip pages, then drop before the clip already there
        tb=await tab("Machines").bounding_box(); await drag(pg, await tiles().nth(1).bounding_box(), (tb["x"]+tb["width"]/2, tb["y"]+tb["height"]/2), hold=950)
        print("flipped to:", await pg.locator(".tab.active").inner_text())
        bell=await pg.locator("#grid .card[data-id]", has_text="bell").locator(".tile").bounding_box()
        await pg.mouse.move(bell["x"]+8, bell["y"]+bell["height"]/2, steps=8)
        print("label:", await pg.locator("#dragLabel").inner_text()); await pg.mouse.up(); await pg.wait_for_timeout(300)
        print("3 flip+place:", await pg.evaluate(STATE))
        await pg.screenshot(path="tests/out/v15.png")
        # 4) multi-select on Machines, drag both onto the Transportation tab
        await tiles().nth(0).click(modifiers=["Control"]); await tiles().nth(1).click(modifiers=["Control"])
        tb=await tab("Transportation").bounding_box(); await drag(pg, await tiles().nth(0).bounding_box(), (tb["x"]+tb["width"]/2, tb["y"]+tb["height"]/2))
        print("label:", await pg.locator("#dragLabel").inner_text()); await pg.mouse.up(); await pg.wait_for_timeout(300)
        print("4 multi move:", await pg.evaluate(STATE))
        # 5) right-click Move to
        await tab("Transportation").click(); await pg.wait_for_timeout(300)
        await tiles().nth(0).click(button="right"); heads=await pg.locator("#ctx .mhead").all_inner_texts(); print("menu heads:", heads)
        await pg.locator("#ctx .mi", has_text="Silly and Funny").first.click(); await pg.wait_for_timeout(600)
        print("5 menu move:", await pg.evaluate(STATE))
        print("drag label removed:", await pg.locator("#dragLabel").count()==0, "| errors", errs); await b.close()
asyncio.run(main())
