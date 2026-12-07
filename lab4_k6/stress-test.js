import http from 'k6/http';
import { check, sleep } from 'k6';

// Постепенный рост нагрузки до отказа
const BASE_URL = 'https://jsonplaceholder.typicode.com';

export const options = {
  stages: [
    { duration: '15s', target: 100 },
    { duration: '15s', target: 500 },
    { duration: '15s', target: 1000 },
    { duration: '30s', target: 1500 },
    { duration: '10s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<1000'],
  },
};

export default function () {
  const res = http.get(`${BASE_URL}/posts/1`);
  check(res, {
    'status is 200': (r) => r.status === 200,
  });
  sleep(1);
}
