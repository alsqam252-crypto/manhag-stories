"""Rebuild audio/dl/<p1|p2|e2p1>-<voice>-<en|both>.mp3 (the ready-made downloads).
Run from anywhere after ANY change to a story or its audio: python3 tools/dl.py"""
import asyncio,sys,os,subprocess,threading,functools,http.server,tempfile
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R))
threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,hsh in (('p1','u6p1'),('p2','u6p2'),('e2p1','pu2p1'),('u1p1','u1p1'),('u1p2','u1p2'),('u2p1','u2p1'),('u2p2','u2p2'),('u3p1','u3p1')):
            if len(sys.argv)>1 and name not in sys.argv[1:]: continue
            c=await b.new_context(service_workers='block',accept_downloads=True)
            await c.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort())   # no lamejs -> WAV, encoded here
            pg=await c.new_page(); await pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html#{hsh}')
            await pg.wait_for_selector('#list .s')
            for v in await pg.evaluate('REC'):
                for mode in ('en','both'):
                    await pg.evaluate(f"window.DL_RENDER=1;setVoice('{v}');document.querySelector('#dlK').value='{mode}'")
                    async with pg.expect_download(timeout=600000) as d: await pg.evaluate("dlRender()")
                    f=tempfile.mktemp(suffix='.wav'); await (await d.value).save_as(f)
                    out=f'{R}/audio/dl/{name}-{v}-{mode}.mp3'
                    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','24000','-b:a','48k',out],check=True); os.remove(f)
                    print(name,v,mode,round(os.path.getsize(out)/1e6,1),'MB',flush=True)
            await c.close()
        await b.close()
asyncio.run(main())
