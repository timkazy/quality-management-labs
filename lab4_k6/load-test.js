import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate } from 'k6/metrics';

// Кастомная метрика доли ошибок
const errorRate = new Rate('errors');

// Публичный API для нагрузочного теста
const BASE_URL = 'https://jsonplaceholder.typicode.com';

// Количество виртуальных пользователей можно задать через переменную окружения:
// k6 run -e VUS=10 load-test.js
const VUS = Number(__ENV.VUS || 20);

export const options = {
  stages: [
    { duration: '10s', target: VUS }, // разогрев
    { duration: '30s', target: VUS }, // удержание нагрузки
    { duration: '10s', target: 0 }, // спад
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'], // 95% запросов быстрее 500 мс
    errors: ['rate<0.01'], // меньше 1% ошибок
  },
};

export default function () {
  // 1. Чтение поста
  const post = http.get(`${BASE_URL}/posts/1`);
  check(post, {
    'post status is 200': (r) => r.status === 200,
    'post loads < 500ms': (r) => r.timings.duration < 500,
  });
  errorRate.add(post.status !== 200);

  // 2. Чтение пользователя
  const user = http.get(`${BASE_URL}/users/1`);
  check(user, {
    'user status is 200': (r) => r.status === 200,
  });
  errorRate.add(user.status !== 200);

  // 3. Создание поста
  const created = http.post(
    `${BASE_URL}/posts`,
    JSON.stringify({ title: 'test', body: 'load test', userId: 1 }),
    { headers: { 'Content-Type': 'application/json' } },
  );
  check(created, {
    'create status is 201': (r) => r.status === 201,
  });
  errorRate.add(created.status !== 201);

  sleep(1);
}
