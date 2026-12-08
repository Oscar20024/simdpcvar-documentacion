// Prueba de carga ligera del piloto (PF-10, punto 10 del docente: rendimiento).
// Qué mide: tiempo de respuesta y errores de la web y de la API con varios usuarios a la vez.
// Solo pide páginas PÚBLICAS (ingreso y /api/v1/health): no inicia sesión, no crea datos y no choca con los límites
// de intentos de login. Dura 3 minutos y llega a 20 usuarios virtuales (el piloto tiene ~6 usuarios reales).
//
// Cómo correrlo (fuera del horario de campo: después de las 14:00 o en domingo), desde la PC o el VPS con Docker:
//   docker run --rm -i grafana/k6 run - < k6_carga.js
// Para guardar el resumen como evidencia:
//   docker run --rm -v "${PWD}:/scripts" grafana/k6 run --summary-export=/scripts/resumen_k6.json /scripts/k6_carga.js   (Windows PowerShell)
//   docker run --rm -i -v "$PWD:/out" grafana/k6 run --summary-export=/out/resumen_k6.json - < k6_carga.js  (Linux)
import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE = __ENV.BASE || 'https://monitoreo.agricolariachuelo.org';

export const options = {
  stages: [
    { duration: '30s', target: 5 },   // subida suave
    { duration: '1m', target: 10 },   // carga normal (más que el uso real del piloto)
    { duration: '1m', target: 20 },   // pico
    { duration: '30s', target: 0 },   // bajada
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],          // menos de 1 % de errores
    http_req_duration: ['p(95)<800'],        // 95 % de las respuestas en menos de 0,8 s (RNF de rendimiento)
    'http_req_duration{pagina:salud}': ['p(95)<300'],
  },
};

export default function () {
  const r1 = http.get(`${BASE}/ingresar/`, { tags: { pagina: 'ingreso' } });
  check(r1, { 'ingreso 200': (r) => r.status === 200 });
  const r2 = http.get(`${BASE}/api/v1/health`, { tags: { pagina: 'salud' } });
  check(r2, { 'salud 200': (r) => r.status === 200, 'salud UP': (r) => r.body && r.body.includes('UP') });
  sleep(1 + Math.random() * 2); // un usuario real no pide páginas sin pausa
}
