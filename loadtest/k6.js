import http from 'k6/http';
import { check } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 20 },
    { duration: '2m', target: 80 },
    { duration: '30s', target: 0 },
  ],
};

export default function () {
  const payload = JSON.stringify({
    tenure_months: 57,
    monthly_charges: 51.01,
    contract: 'month-to-month',
    internet_service: 'fiber',
    support_calls: 3,
  });

  const response = http.post(
    `${__ENV.BASE_URL}/predict`,
    payload,
    { headers: { 'Content-Type': 'application/json' } }
  );

  check(response, {
    'status is 200': (r) => r.status === 200,
  });
}
