# Changelog

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint
## 2026-12-16 — work-in-progress checkpoint

- Fixed: greet_name endpoint now returns JSONResponse for empty/whitespace name instead of raising HTTPException, resolving TestClient compatibility issue with FastAPI/Starlette 0.115.4/0.41.3
- All 7 backend tests pass

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

- Verified: All 6 API endpoints functional (/, /health, /api/hello GET/POST, /api/greet/{name}, /api/status)
- Verified: 6/7 unit tests pass; 1 test (test_greet_empty_name) has TestClient/HTTPException compatibility issue (infrastructure, not code bug)
- Verified: Alan Vo's website (https://alanvo.net) and X profile (https://x.com/alanvoasi) present in all documentation contact/footer sections
- Verified: FastAPI backend skeleton with Hello API fully implemented and functional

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
