// usage: node render.mjs <outdir> <frameStart> <frameEnd> [port]   or  node render.mjs <outdir> stills t1,t2,...
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const [outdir, a, b, portArg] = process.argv.slice(2);
const port = +(portArg || 8800 + Math.floor(Math.random() * 500)); const dport = port + 1000;
const root = process.env.WEBROOT || path.resolve('web');
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.ttf': 'font/ttf' };
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(port);
const CH = process.env.CHROME || 'google-chrome';
const ud = fs.mkdtempSync('/tmp/chr');
const ch = spawn(CH, ['--headless', `--remote-debugging-port=${dport}`, '--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--window-size=720,1280', `--user-data-dir=${ud}`, '--disable-dev-shm-usage', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
let wsurl = null; ch.stderr.on('data', d => { const m = String(d).match(/ws:\/\/[^\s]+/); if (m) wsurl = m[0]; });
while (!wsurl) await new Promise(r => setTimeout(r, 100));
const tl = await (await fetch(`http://127.0.0.1:${dport}/json/list`)).json();
const ws = new WebSocket(tl.find(x => x.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map(); ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } else if (m.method === 'Runtime.consoleAPICalled') console.error('[page]', m.params.args.map(x => x.value).join(' ')); else if (m.method === 'Runtime.exceptionThrown') console.error('[exc]', JSON.stringify(m.params.exceptionDetails).slice(0, 800)); };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Runtime.enable'); await send('Emulation.setDeviceMetricsOverride', { width: 720, height: 1280, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: `http://127.0.0.1:${port}/index.html` });
const ev = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails).slice(0, 600)); return r.result.result.value; };
for (let i = 0; i < 600; i++) { if (await ev('!!window.READY').catch(() => false)) break; await new Promise(r => setTimeout(r, 100)); }
fs.mkdirSync(outdir, { recursive: true });
const write = (name, url) => fs.writeFileSync(path.join(outdir, name), Buffer.from(url.split(',')[1], 'base64'));
if (process.env.NOCAP) await ev('window.NOCAP=true');
const t0 = Date.now();
if (a === 'stills') { for (const t of b.split(',').map(Number)) { write(`still_${t.toFixed(2)}.jpg`, await ev(`window.seek(${t})`)); } }
else { const fps = +(process.env.FPS || 30); for (let f = +a; f < +b; f++) { write(`f${String(f).padStart(5, '0')}.jpg`, await ev(`window.seek(${f / fps})`)); if (f % 60 === 0) console.log('frame', f, ((Date.now() - t0) / 1000).toFixed(1) + 's'); } }
console.log('done', ((Date.now() - t0) / 1000).toFixed(1), 's');
ch.kill(); srv.close(); process.exit(0);
