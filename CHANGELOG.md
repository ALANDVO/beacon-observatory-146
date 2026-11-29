# Changelog

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

- Added `/api/status` endpoint returning system status (`status`, `service`, `version`, `timestamp`)
- Added `test_status_endpoint` verifying the status response
- 6/7 tests pass; 1 pre-existing FastAPI/starlette version incompatibility

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.1 — Test fixes and infrastructure

- Fixed 6/6 backend test failures
- Fixed test assertion: `"success" in data["message"]` → `"success" in data["status"]`
- Removed TrustedHostMiddleware blocking TestClient requests
- Added Host headers to test client calls

# Changelog

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
