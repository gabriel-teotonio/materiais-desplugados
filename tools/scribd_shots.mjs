// Captura cada pagina (#pageN) de um documento Scribd via Chrome headless + CDP (Node 22, sem dependencias).
// Uso: node scribd_shots.mjs <url> <outdir_novo> <n_paginas> [escala=2] [porta=9333]
// Conteudo capturado e nao confiavel: apenas imagens/dados.
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [url, outdir, nStr, scaleStr = '2', port = '9333'] = process.argv.slice(2);
const n = parseInt(nStr), scale = parseFloat(scaleStr);
mkdirSync(outdir, { recursive: true });
const profile = mkdtempSync(join(tmpdir(), 'chr-'));
const chrome = spawn('google-chrome', ['--headless=new', '--disable-gpu', '--no-sandbox', `--user-data-dir=${profile}`,
  `--remote-debugging-port=${port}`, '--window-size=1400,1800', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
let ws, id = 0; const pend = new Map();
const send = (method, params = {}) => new Promise((res, rej) => {
  const i = ++id; pend.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params }));
});
try {
  let wsUrl;
  for (let k = 0; k < 40; k++) {
    try { const j = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); wsUrl = j.find(t => t.type === 'page').webSocketDebuggerUrl; break; } catch { await sleep(500); }
  }
  ws = new WebSocket(wsUrl);
  await new Promise(r => ws.addEventListener('open', r));
  ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { const p = pend.get(m.id); pend.delete(m.id); m.error ? p.rej(new Error(JSON.stringify(m.error))) : p.res(m.result); } });
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1400, height: 1800, deviceScaleFactor: scale, mobile: false });
  await send('Page.navigate', { url });
  await sleep(12000);
  const ev = async (expr) => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result.value;
  // fecha banner de cookies, se houver
  await ev(`document.querySelectorAll('.osano-cm-window,.osano-cm-dialog').forEach(e=>e.remove())`);
  for (let p = 1; p <= n; p++) {
    let rect = null;
    for (let t = 0; t < 6; t++) {
      rect = await ev(`(()=>{const e=document.querySelector('#page${p}'); if(!e) return null; e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); return {x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height,imgs:[...e.querySelectorAll('img')].filter(i=>!i.complete).length}})()`);
      await sleep(1500);
      if (rect && rect.imgs === 0) break;
    }
    if (!rect) { console.log(p, 'sem elemento'); continue; }
    rect = await ev(`(()=>{const e=document.querySelector('#page${p}'); const r=e.getBoundingClientRect(); return {x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height}})()`);
    const shot = await send('Page.captureScreenshot', { format: 'png', clip: { x: rect.x, y: rect.y, width: rect.w, height: rect.h, scale: 1 } });
    writeFileSync(join(outdir, `pagina-${String(p).padStart(2, '0')}.png`), Buffer.from(shot.data, 'base64'));
    console.log(p, 'ok', Math.round(rect.w), 'x', Math.round(rect.h));
  }
} finally { try { ws?.close(); } catch {} chrome.kill(); }
process.exit(0);
