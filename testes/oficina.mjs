// Confere cada oficina do jogo: a solução passa em todos os testes e o código inicial não passa.
// Cada execução roda num Worker com prazo, para um laço infinito não travar o CI.
import { readFileSync } from "node:fs";
import { Worker } from "node:worker_threads";
// uso: node testes/oficina.mjs [arquivo.json com {missoes:{...}} ou lista de missões]
const bruto = JSON.parse(readFileSync(process.argv[2] || new URL("../conteudo/jogo.json", import.meta.url), "utf8"));
const jogo = Array.isArray(bruto) ? { missoes: Object.fromEntries(bruto.map((m) => [m.id, m])) } : bruto;
const motor = new URL("../js/jogo/oficina-motor.js", import.meta.url).href;
function executar(codigo, testes) {
  return new Promise((ok, falha) => {
    const w = new Worker(`import { rodar } from ${JSON.stringify(motor)}; import { parentPort, workerData } from "node:worker_threads"; parentPort.postMessage(rodar(workerData.codigo, workerData.testes));`, { eval: true, type: "module", workerData: { codigo, testes } });
    const t = setTimeout(() => { w.terminate(); falha(new Error("tempo esgotado")); }, 3000);
    w.on("message", (m) => { clearTimeout(t); w.terminate(); ok(m); }); w.on("error", (e) => { clearTimeout(t); falha(e); });
  });
}
let n = 0, erros = 0;
for (const [id, m] of Object.entries(jogo.missoes)) {
  for (const e of [...m.etapas, m.transf]) {
    if (e.tipo !== "oficina") continue; n++;
    const sol = await executar(e.solucao, e.testes);
    if (sol.erro || !sol.every((t) => t.ok)) { erros++; console.error(`✗ ${id}: a solução não passa`, JSON.stringify(sol.erro || sol.filter((t) => !t.ok).map((t) => [t.nome, t.passos.at(-1)]), null, 1).slice(0, 1500)); }
    const ini = await executar(e.inicial, e.testes);
    if (!ini.erro && ini.every((t) => t.ok)) { erros++; console.error(`✗ ${id}: o código inicial já passa`); }
  }
}
console.log(`${n} oficinas conferidas, ${erros} problemas`);
if (erros) process.exit(1);
