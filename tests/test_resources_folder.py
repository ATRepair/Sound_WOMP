import asyncio, os, base64, json
from playwright.async_api import async_playwright
P=os.path.abspath("Sound-WOMP.html")
wav=base64.b64encode(open("tests/fixtures/bell.wav","rb").read()).decode()
LIST="""async () => { const out=[]; const walk=async (d,p)=>{ for await (const [n,h] of d.entries()){ if(h.kind==='file'){ if(n.endsWith('.crswap')) continue; try{ const f=await h.getFile(); out.push(p+n+' ('+f.size+')'); }catch(e){ out.push(p+n+' (busy)'); } } else await walk(h,p+n+'/'); } }; await walk(await navigator.storage.getDirectory(),''); return out.sort(); }"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        ctx=await b.new_context(viewport={"width":1280,"height":860})
        HTML=open(P,"rb").read()
        await ctx.route("https://womp.test/**", lambda r: r.fulfill(status=200, body=HTML, content_type="text/html"))
        pg=await ctx.new_page()
        await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const e=document.getElementById('starterData'); if(e) e.remove();})")
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto("https://womp.test/Sound%20WOMP%20Rev%2010.html"); await pg.wait_for_timeout(500)
        print("chk", await pg.evaluate("navigator.storage.getDirectory().then(()=>'ok',e=>e.name)"))
        await pg.set_input_files("#addFiles",["tests/fixtures/Applause_sound.wav","tests/fixtures/drum-roll.mp3","tests/fixtures/bell.wav"]); await pg.wait_for_timeout(500)
        print("chk", await pg.evaluate("navigator.storage.getDirectory().then(()=>'ok',e=>e.name)"))
        # sizes via context menu
        await pg.locator("#grid .card[data-id] .tile").nth(0).click(button="right")
        await pg.locator("#ctx .mi", has_text="Large").click(); await pg.keyboard.press("Escape")
        await pg.locator("#grid .card[data-id] .tile").nth(2).click(button="right")
        await pg.locator("#ctx .mi", has_text="Small").click(); await pg.keyboard.press("Escape"); await pg.mouse.click(5,400)
        print("classes", await pg.eval_on_selector_all("#grid .card[data-id]","els=>els.map(e=>e.className+' w='+Math.round(e.getBoundingClientRect().width))"))
        await pg.screenshot(path="tests/out/v6_sizes.png")
        print("chk", await pg.evaluate("navigator.storage.getDirectory().then(()=>'ok',e=>e.name)"))
        # icon via drop image
        # connect OPFS as the folder
        print("conn", await pg.evaluate("""async()=>{ const log=[]; for (const m of ['getFileHandle','getDirectoryHandle','removeEntry']){ const o=FileSystemDirectoryHandle.prototype[m]; FileSystemDirectoryHandle.prototype[m]=async function(n,x){ try{ return await o.call(this,n,x);}catch(e){ log.push(m+' '+n+': '+e.name); throw e; } }; }
 const ow=FileSystemFileHandle.prototype.createWritable; FileSystemFileHandle.prototype.createWritable=async function(x){ try{ return await ow.call(this,x);}catch(e){ log.push('createWritable '+this.name+': '+e.name); throw e; } };
 try{ const r=await navigator.storage.getDirectory(); await window.SoundWOMP.useFolderHandle(r); log.push('ok'); }catch(e){ log.push('TOP '+e.name+' '+e.message); } return log; }""")); await pg.wait_for_timeout(800)
        print("files", await pg.evaluate(LIST))
        print("status", await pg.locator("#status").inner_text())
        # put a file into import/Fun and scan
        await pg.evaluate("""async(b64)=>{ const r=await navigator.storage.getDirectory(); const res=await r.getDirectoryHandle('resources'); const imp=await res.getDirectoryHandle('import'); const fun=await imp.getDirectoryHandle('Fun',{create:true});
           const fh=await fun.getFileHandle('crowd cheer.wav',{create:true}); const w=await fh.createWritable(); await w.write(Uint8Array.from(atob(b64),c=>c.charCodeAt(0))); await w.close(); await window.SoundWOMP.scanImports(); }""", wav)
        await pg.wait_for_timeout(1500)
        print("tabs", await pg.locator(".tab[data-cat]").all_inner_texts())
        files=await pg.evaluate(LIST); print("files2", files)
        cfg=await pg.evaluate("async()=>{ const r=await navigator.storage.getDirectory(); const res=await r.getDirectoryHandle('resources'); return await (await (await res.getFileHandle('sound-womp.json')).getFile()).text(); }")
        j=json.loads(cfg); print("cfg clips", [(c['name'],c['size'],c['audioFile'],c['cats']) for c in j['clips']], "cats", [c['name'] for c in j['cats']])
        # rename a clip -> old audio file removed
        await pg.locator("#grid .card[data-id] .tile").nth(1).click(button="right"); await pg.locator("#ctx .mi", has_text="Edit tile").click()
        await pg.fill("#eName","Renamed Drum"); await pg.click("#eSave"); await pg.wait_for_timeout(1600)
        print("files3", [f for f in await pg.evaluate(LIST) if f.startswith('resources/audio')])
        # wipe browser storage copy and load from folder
        await pg.evaluate("async()=>{ indexedDB.deleteDatabase('meeting-soundboard'); }")
        await pg.reload(); await pg.wait_for_timeout(600)
        print("after wipe clips", await pg.locator("#grid .card[data-id]").count())
        await pg.evaluate("async()=>{ const r=await navigator.storage.getDirectory(); await window.SoundWOMP.useFolderHandle(r); }"); await pg.wait_for_timeout(1500)
        print("loaded", await pg.locator("#grid .card[data-id] .nm").all_inner_texts(), await pg.locator(".tab[data-cat]").all_inner_texts())
        print("errors", errs)
        await b.close()
asyncio.run(main())
