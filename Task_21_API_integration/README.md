Done = an Open-Meteo weather CLI is built cleanly in modular Python with timeouts, retries, exponential backoff + jitter, `Retry-After`, typed errors, and mocked + live tests.
Result = `weather/` package (`client.py`, `config.py`, `models.py`, `errors.py`, `cli.py`) passes 8/8 offline mocked/secret tests; live API smoke status is recorded honestly in `docs/output.txt`.

## What this does
- Resolves a city name via Open-Meteo Geocoding API and fetches current temperature, windspeed, and weather code from Open-Meteo Forecast API.
- Handles timeouts, `HTTP 429` (`Retry-After`), `5xx` retries with exponential backoff + jitter, immediate failure on non-retryable `4xx`, and strict JSON schema validation.
- Loads optional `OPEN_METEO_API_KEY` and retry/timeout settings from environment variables / `.env` (`.env.example` provided).

## How to run it
From `Task_21_API_integration` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v -m "not live"
python weather_cli.py London
```

To run the optional live API smoke test:

```powershell
pytest -v -m live
```

## Output evidence
Real test and CLI output is saved in [`docs/output.txt`](./docs/output.txt) and failure modes are documented in [`docs/FAILURE_MODES.md`](./docs/FAILURE_MODES.md).

## How I used AI
- The Antigravity AI agent drafted the initial `weather_cli.py` prototype, modular `weather/` package, `responses` unit tests, and `FAILURE_MODES.md`.
- I verified every retry path with `responses` (patching `time.sleep`), added `tests/test_no_secrets.py` to enforce zero hardcoded credentials, and recorded real offline/live outputs in `docs/output.txt`.

## Key decisions
1. **Separate `CityNotFound`, `ApiUnavailable`, and `InvalidResponse` exceptions instead of generic `RuntimeError`:**
   - *Alternative:* Let `requests.HTTPError` or `KeyError` bubble up.
   - *Trade-off:* Domain errors let callers and the CLI distinguish user typos (`CityNotFound`) from upstream outages (`ApiUnavailable`) or schema changes (`InvalidResponse`).
2. **Mock `time.sleep` in unit tests and mark real HTTP calls `@pytest.mark.live`:**
   - *Alternative:* Hit Open-Meteo on every test run or sleep real seconds during retry tests.
   - *Trade-off:* Offline tests stay deterministic and sub-second even in air-gapped CI, while `@pytest.mark.live` preserves an opt-in real-network check.

## What I learned
<!-- Edit in your own words before submitting -->
- Retrying `4xx` client errors wastes quota and hides bugs; only `429` and `5xx`/network errors should retry.
- Respecting `Retry-After` on `429` before falling back to exponential backoff + jitter keeps retry logic polite.
- Using `responses` with a monkeypatched `time.sleep` lets you assert exact retry counts and sleep durations in milliseconds.
- Adding a `test_no_secrets.py` regex check ensures `.env.example` placeholders never accidentally become hardcoded keys in `.py` files.
- Separating `config.py`, `models.py`, `errors.py`, and `client.py` makes each layer easy to test independently.

## One thing I would do differently next time
Support `HTTP-date` strings in `Retry-After` in addition to numeric seconds.

## Checklist
- [x] Initial `weather_cli.py` prototype refactored into `weather/` (`client.py`, `config.py`, `models.py`, `errors.py`, `cli.py`)
- [x] Timeouts, exponential backoff + jitter, `Retry-After` on 429, no retry on non-429 4xx
- [x] `.env.example` with optional `OPEN_METEO_API_KEY`
- [x] `responses` unit tests + `test_no_secrets.py` passing (`8 passed`)
- [x] `docs/FAILURE_MODES.md` and `docs/output.txt`
- [x] Fresh-clone verification passed
