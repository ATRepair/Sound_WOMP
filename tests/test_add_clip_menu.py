import asyncio, os, base64
from playwright.async_api import async_playwright
P=os.path.abspath("Sound-WOMP.html")
wav=base64.b64encode(open("tests/fixtures/bell.wav","rb").read()).decode()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required","--use-fake-ui-for-media-stream","--use-fake-device-for-media-stream"])
        pg=await b.new_page(viewport={"width":1280,"height":860})
        await pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const e=document.getElementById('starterData'); if(e) e.remove();})")
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        await pg.goto("file://"+P); await pg.wait_for_timeout(500)
        names=lambda: pg.locator("#grid .card[data-id] .nm").all_inner_texts()
        # add card menu -> web address (data: URL works without network)
        # simulated file drop onto board
        await pg.evaluate("""async (b64) => {
          const bytes=Uint8Array.from(atob(b64),c=>c.charCodeAt(0));
          const f=new File([bytes],'dropped_horn.wav',{type:'audio/wav'});
          const dt=new DataTransfer(); dt.items.add(f);
          const el=document.querySelector('#mainBoard'); const r=el.getBoundingClientRect();
          const o={dataTransfer:dt,bubbles:true,cancelable:true,clientX:r.left+600,clientY:r.top+300};
          el.dispatchEvent(new DragEvent('dragenter',o)); el.dispatchEvent(new DragEvent('dragover',o));
          window.__msg=document.querySelector('#dropMsg').textContent;
          el.dispatchEvent(new DragEvent('drop',o));
        }""", wav); await pg.wait_for_timeout(800)
        print("overlay msg", await pg.evaluate("window.__msg"), "| hidden:", await pg.evaluate("document.querySelector('#dropOverlay').classList.contains('hidden')"))
        print("after drop", await names())
        # drop link (uri-list) onto board
        await pg.evaluate("""(b64)=>{ const dt=new DataTransfer(); dt.setData('text/uri-list','data:audio/wav;base64,'+b64);
          const el=document.querySelector('#mainBoard'); const r=el.getBoundingClientRect();
          el.dispatchEvent(new DragEvent('drop',{dataTransfer:dt,bubbles:true,cancelable:true,clientX:r.left+600,clientY:r.top+300})); }""", wav)
        await pg.wait_for_timeout(800); print("after link drop", await names())
        await pg.screenshot(path="tests/out/v5.png")
        print("errors", errs)
        await b.close()
asyncio.run(main())
