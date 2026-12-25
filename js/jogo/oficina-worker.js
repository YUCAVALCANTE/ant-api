// Roda o código da pessoa longe da página: se travar num laço, a página mata o Worker.
import { rodar } from "./oficina-motor.js";
self.onmessage = (e) => { const { codigo, testes } = e.data; self.postMessage(rodar(codigo, testes)); };
