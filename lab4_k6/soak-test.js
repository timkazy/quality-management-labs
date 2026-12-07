import http from 'k6/http';
import { check, sleep } from 'k6';

// Длительная постоянная нагрузка на локальное приложение
const BASE_URL = __ENV.HOST || 'http://host.docker.internal:8000';

export const options = {
  vus: Number(__ENV.VUS || 10),
  duration: __ENV.DURATION || '30m',
  thresholds: {
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  const res = http.get(`${BASE_URL}/posts/1`);
  check(res, {
    'status is 200': (r) => r.status === 200,
  });
  sleep(1);
}
