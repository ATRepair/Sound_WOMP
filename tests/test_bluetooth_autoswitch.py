import asyncio, os
from playwright.async_api import async_playwright
INIT = """
window.__hp = !location.search.includes('nohp');
const base = [
  {deviceId:'default', kind:'audiooutput', label:'Default - Speakers (Realtek(R) Audio)', groupId:'g0'},
  {deviceId:'spk1', kind:'audiooutput', label:'Speakers (Realtek(R) Audio)', groupId:'g1'},
  {deviceId:'cab1', kind:'audiooutput', label:'CABLE Input (VB-Audio Virtual Cable)', groupId:'g2'},
  {deviceId:'mic1', kind:'audioinput', label:'Microphone Array (Realtek(R) Audio)', groupId:'g1'},
  {deviceId:'cabo', kind:'audioinput', label:'CABLE Output (VB-Audio Virtual Cable)', groupId:'g2'},
];
const hp = [{deviceId:'bt-'+Math.random().toString(36).slice(2,6), kind:'audiooutput', label:'Headphones (Wireless Headphones Stereo)', groupId:'g3'},
            {deviceId:'bthf', kind:'audiooutput', label:'Headset (Wireless Headphones Hands-Free AG Audio)', groupId:'g3'}];
navigator.mediaDevices.enumerateDevices = async () => (window.__hp ? base.concat(hp) : base).map(d=>({...d, toJSON(){return d;}}));
navigator.mediaDevices.getUserMedia = async () => { const c=new AudioContext(); return c.createMediaStreamDestination().stream; };
AudioContext.prototype.setSinkId = async function(id){ window.__sinkLog = (window.__sinkLog||[]).concat([id]); };
HTMLMediaElement.prototype.setSinkId = async function(id){};
window.__fire = () => navigator.mediaDevices.dispatchEvent(new Event('devicechange'));
"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); ctx=await b.new_context(viewport={"width":1300,"height":950})
        await ctx.add_init_script(INIT); pg=await ctx.new_page()
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        await pg.goto("file://"+os.path.abspath("Sound-WOMP.html")); await pg.wait_for_timeout(800); await pg.mouse.click(5,600)
        await pg.click("#setBtn"); await pg.select_option("#sOutA", label="CABLE Input (VB-Audio Virtual Cable)"); await pg.wait_for_timeout(200)
        await pg.click("[data-stab=audio]"); await pg.wait_for_timeout(300)
        print("guessed headphones:", await pg.locator("#autoHp").input_value(), "| speakers:", await pg.locator("#autoSpk").input_value())
        await pg.check("#autoOn"); await pg.wait_for_timeout(400)
        print("state:", await pg.locator("#autoState").inner_text(), "| toast:", await pg.locator("#toast").inner_text())
        await pg.screenshot(path="tests/out/v17_auto.png")
        await pg.click("#sClose")
        st = lambda: pg.locator("#status").inner_text()
        print("status (hp on):", (await st()).replace("\n"," | "))
        await pg.evaluate("window.__hp=false; window.__fire()"); await pg.wait_for_timeout(500)
        print("after disconnect:", (await st()).replace("\n"," | "), "| toast:", await pg.locator("#toast").inner_text())
        await pg.evaluate("window.__hp=true; window.__fire()"); await pg.wait_for_timeout(500)
        print("after reconnect:", (await st()).replace("\n"," | "), "| toast:", await pg.locator("#toast").inner_text())
        await pg.click("#setBtn"); await pg.click("[data-stab=audio]"); await pg.wait_for_timeout(200)
        print("setup mode:", "speakers" if "sp" in (await pg.locator("#ioPanel").get_attribute("class")) else "headset", "| Output 2 row:", [l for l in (await pg.locator("#ioStat").inner_text()).split("\n") if "WH-1000" in l or "Realtek" in l][:1])
        await pg.click("#sClose")
        # disconnect while closed, then reload: start-up picks speakers
        await pg.goto("file://"+os.path.abspath("Sound-WOMP.html")+"?nohp"); await pg.wait_for_timeout(1000)
        print("start-up without headphones:", (await st()).replace("\n"," | "))
        print("debug:", await pg.evaluate("async()=>{ const d=await navigator.mediaDevices.enumerateDevices(); const r=indexedDB.open('meeting-soundboard',2); const db=await new Promise(x=>r.onsuccess=()=>x(r.result)); const s=await new Promise(x=>{ const q=db.transaction('kv').objectStore('kv').get('state'); q.onsuccess=()=>x(q.result); }); return {devs:d.map(x=>x.label), hpFlag:sessionStorage.getItem('hp'), auto:s.settings.auto, outB:s.settings.outB}; }"))
        print("sink log:", await pg.evaluate("window.__sinkLog||[]"))
        print("errors", errs); await b.close()
asyncio.run(m())
