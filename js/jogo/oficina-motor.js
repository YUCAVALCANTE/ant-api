// Oficina da Colônia Atlas: roda o código que a pessoa escreveu (uma função tratar(pedido, ctx))
// contra uma bateria de pedidos e confere o comportamento. Puro: o navegador chama dentro de um Worker
// (js/jogo/oficina-worker.js) e o teste do CI chama no Node.

// ---------- SHA-256 e HMAC (para webhooks assinados), sem dependências ----------
const K = new Uint32Array([0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2]);
function bytes(s) { return typeof s === "string" ? new TextEncoder().encode(s) : s; }
function sha256(dados) {
  const m = bytes(dados), l = m.length, n = ((l + 9 + 63) >> 6) << 6, b = new Uint8Array(n);
  b.set(m); b[l] = 0x80; const dv = new DataView(b.buffer); dv.setUint32(n - 4, l * 8); dv.setUint32(n - 8, Math.floor(l / 0x20000000));
  const H = new Uint32Array([0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]), w = new Uint32Array(64);
  const r = (x, k) => (x >>> k) | (x << (32 - k));
  for (let o = 0; o < n; o += 64) {
    for (let i = 0; i < 16; i++) w[i] = dv.getUint32(o + i * 4);
    for (let i = 16; i < 64; i++) { const a = w[i - 15], c = w[i - 2]; w[i] = (w[i - 16] + (r(a, 7) ^ r(a, 18) ^ (a >>> 3)) + w[i - 7] + (r(c, 17) ^ r(c, 19) ^ (c >>> 10))) >>> 0; }
    let [a, bb, c, d, e, f, g, h] = H;
    for (let i = 0; i < 64; i++) {
      const t1 = (h + (r(e, 6) ^ r(e, 11) ^ r(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i]) >>> 0;
      const t2 = ((r(a, 2) ^ r(a, 13) ^ r(a, 22)) + ((a & bb) ^ (a & c) ^ (bb & c))) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = bb; bb = a; a = (t1 + t2) >>> 0;
    }
    H[0] += a; H[1] += bb; H[2] += c; H[3] += d; H[4] += e; H[5] += f; H[6] += g; H[7] += h;
  }
  const out = new Uint8Array(32); const ov = new DataView(out.buffer); H.forEach((x, i) => ov.setUint32(i * 4, x)); return out;
}
const hex = (u) => Array.from(u, (x) => x.toString(16).padStart(2, "0")).join("");
export function hmacSha256Hex(segredo, msg) {
  let k = bytes(segredo); if (k.length > 64) k = sha256(k);
  const kk = new Uint8Array(64); kk.set(k);
  const ip = kk.map((x) => x ^ 0x36), op = kk.map((x) => x ^ 0x5c), m = bytes(msg);
  const a = new Uint8Array(64 + m.length); a.set(ip); a.set(m, 64);
  const inner = sha256(a); const bb = new Uint8Array(96); bb.set(op); bb.set(inner, 64);
  return hex(sha256(bb));
}

// ---------- execução ----------
const copia = (x) => (x === undefined ? undefined : JSON.parse(JSON.stringify(x)));
function minusculas(h) { const o = {}; for (const [k, v] of Object.entries(h || {})) o[k.toLowerCase()] = String(v); return o; }
function pegar(obj, caminho) { return caminho.split(".").reduce((o, k) => (o == null ? undefined : o[k]), obj); }
function igual(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

function montarPedido(p) {
  const [caminho, q = ""] = (p.rota || "/").split("?");
  const consulta = {}; for (const par of q.split("&").filter(Boolean)) { const [k, v = ""] = par.split("="); consulta[decodeURIComponent(k)] = decodeURIComponent(v); }
  const corpoCru = p.corpo == null ? "" : typeof p.corpo === "string" ? p.corpo : JSON.stringify(p.corpo);
  let corpo = null; try { corpo = corpoCru ? JSON.parse(corpoCru) : null; } catch { corpo = undefined; }
  return Object.freeze({ metodo: p.metodo || "GET", caminho, consulta, cabecalhos: minusculas(p.cabecalhos), corpoCru, corpo });
}

function novoCtx(teste) {
  let relogio = teste.relogio ?? 1797850800000; let seq = 0; const logs = [];
  return {
    ctx: {
      dados: copia(teste.dados) || {},
      agora: () => relogio,
      novoId: (prefixo = "id") => `${prefixo}_${++seq}`,
      hmacSha256Hex,
      iguaisTempoConstante: (a, b) => { a = String(a); b = String(b); let d = a.length ^ b.length; for (let i = 0; i < Math.max(a.length, b.length); i++) d |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0); return d === 0; },
      log: (...x) => logs.push(x.map((v) => (typeof v === "string" ? v : JSON.stringify(v))).join(" ")),
    },
    avancar: (s) => { relogio += s * 1000; }, logs,
  };
}

function conferir(resp, esp) {
  const falhas = [];
  if (esp.status !== undefined && resp.status !== esp.status) falhas.push(`status ${resp.status}, esperado ${esp.status}`);
  const h = minusculas(resp.cabecalhos);
  for (const [k, v] of Object.entries(esp.cabecalhos || {})) {
    const got = h[k.toLowerCase()];
    if (v === true ? got === undefined : v === false ? got !== undefined : got !== String(v)) falhas.push(v === true ? `falta o cabeçalho ${k}` : v === false ? `não devia ter ${k}` : `${k}: ${got ?? "(ausente)"}, esperado ${v}`);
  }
  for (const [c, v] of Object.entries(esp.campos || {})) { const got = pegar(resp.corpo, c); if (!igual(got, v)) falhas.push(`corpo.${c} = ${JSON.stringify(got)}, esperado ${JSON.stringify(v)}`); }
  for (const c of esp.tem || []) if (pegar(resp.corpo, c) === undefined) falhas.push(`falta corpo.${c}`);
  for (const c of esp.naoTem || []) if (pegar(resp.corpo, c) !== undefined) falhas.push(`corpo.${c} não devia aparecer`);
  if (esp.dados) for (const [c, v] of Object.entries(esp.dados)) if (!igual(pegar(resp._dados, c), v)) falhas.push(`dados.${c} = ${JSON.stringify(pegar(resp._dados, c))}, esperado ${JSON.stringify(v)}`);
  return falhas;
}

/** codigo: texto com function tratar(pedido, ctx); testes: [{nome, dados?, relogio?, passos:[{pedido, espera, avancar?}]}]
 *  devolve [{nome, ok, passos:[{pedido, resposta, falhas}]}] ; erro de sintaxe vira {erro} */
export function rodar(codigo, testes) {
  let fabrica;
  try { fabrica = new Function(`"use strict";\n${codigo}\n;return typeof tratar === "function" ? tratar : null;`); }
  catch (e) { return { erro: `Erro de sintaxe: ${e.message}` }; }
  const res = [];
  for (const t of testes) {
    let tratar; try { tratar = fabrica(); } catch (e) { return { erro: `Erro ao carregar: ${e.message}` }; }
    if (!tratar) return { erro: "Não achei a função tratar(pedido, ctx)." };
    const { ctx, avancar } = novoCtx(t); const passos = []; let ok = true;
    for (const p of t.passos) {
      if (p.avancar) avancar(p.avancar);
      const pedido = montarPedido(p.pedido); let resp;
      try { resp = tratar(pedido, ctx) || {}; if (typeof resp.then === "function") throw new Error("tratar precisa devolver a resposta direto, sem async"); }
      catch (e) { resp = { status: 500, corpo: { erro: String(e && e.message || e) }, _excecao: true }; }
      resp = { status: resp.status, cabecalhos: resp.cabecalhos || {}, corpo: copia(resp.corpo), _dados: ctx.dados };
      const falhas = conferir(resp, p.espera || {}); if (falhas.length) ok = false;
      delete resp._dados; passos.push({ pedido: p.pedido, resposta: resp, falhas });
      if (!ok && p.para !== false) break;
    }
    res.push({ nome: t.nome, ok, passos });
  }
  return res;
}
