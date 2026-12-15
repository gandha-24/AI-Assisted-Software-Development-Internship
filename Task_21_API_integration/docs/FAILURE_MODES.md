# Open-Meteo API Failure Modes

| Failure Mode | Trigger | Client Behaviour | Exception / Exit Code |
| :--- | :--- | :--- | :--- |
| City not found | Empty `results` list or blank city string | Fails fast without retrying | `CityNotFound` (CLI exits `1`) |
| Rate limited (`HTTP 429`) | Upstream returns `429` | Reads `Retry-After` header if numeric, sleeps, retries up to `max_retries` | `ApiUnavailable` if retries exhausted |
| Transient `5xx` (`500`, `502`, `503`, `504`) | Upstream server error | Exponential backoff (`base * 2^attempt`) + up to 25% jitter | `ApiUnavailable` if retries exhausted |
| Non-retryable `4xx` (`400`, `401`, `403`, `404`) | Bad query or auth error | Fails immediately after 1 request (no retry) | `ApiUnavailable` |
| Network timeout / connection error | `requests.RequestException` | Retries with exponential backoff + jitter up to `max_retries` | `ApiUnavailable` |
| Malformed JSON or missing fields | Non-JSON body or missing `latitude`/`current_weather` | Fails immediately without retrying | `InvalidResponse` |
