# webai — Jumex public sandbox backend

One standard-library Python WSGI process serving the public interview, guarded chat
and lead capture on jumex.org. No third-party dependencies, no build step.

- code: `webai.py`
- unit: `~/.config/systemd/user/webai.service` (dam, `webai.service`, enabled)
- env: `~/.config/webai/webai.env` (no secrets; names the key file)
- bind: `0.0.0.0:9096` on dam — reachable from nest (Caddy) on the LAN only; no
  router port is forwarded to it. Caddy publishes it as
  `https://www.jumex.org/webai-api/*` (`handle_path`, prefix stripped).
- state: `/home/mark/.local/state/webai/leads.db` (0700 dir, 0600 sqlite, WAL),
  append-only `leads` / `interviews` / `chat_hits`.
- key: `~/.config/secrets/strata-poly-nest.key`, read per call, never logged.
  (The 2026-12-04 brief named `strata-poly.key`; that key returns 401 on this lane.
  The provider config `strata-poly-nest` uses this file — verified with a direct
  call: HTTP 200, "LANE OK", 1.17 s.)

## Endpoints

Both prefixes work: public `/webai-api/<x>` (Caddy strips the prefix) and local
`/api/webai/<x>` for direct testing on 127.0.0.1. The frontend uses the public one.

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | liveness + circuit state; no hosts or secrets |
| GET | `/interview` | the four deterministic questions |
| POST | `/interview` | body `{"answers":{...}}`; stores answers, returns a summary |
| POST | `/chat` | body `{"message":"..."}`; one guarded model call |
| POST | `/lead` | body `{name,email,role,company,segment,problem,timeline,consent}` |

`/chat` responses:

- live: `{"reply":"...","fallback":false}`
- lane busy / failing / circuit open: `{"reply":null,"fallback":true,"reason":"busy"}`
  (HTTP 200 so the page can offer the interview and lead form instead of blocking)
- rate limited: HTTP 429 `{"reply":null,"fallback":true,"error":"rate_minute"}`

## The model lane

nest `:11551`, model `qwen4-35b-a3b-ud-iq2_xs`. The lane is single and shared with
the claws, so this service is deliberately small:

- global lock, non-blocking acquire — **concurrency 1**; a second caller falls back
  immediately rather than queueing;
- 19.5 s socket timeout inside a 20 s request budget;
- `max_tokens` 256, one message of context (the posted message only), no history;
- circuit breaker: 3 consecutive lane failures open it for 60 s;
- every failure path returns the fallback shape, never an exception page.

## Rate limits

5 chat messages per minute per IP and 40 per day, persisted in sqlite so a restart
does not reset them. The IP is the **last** `X-Forwarded-For` entry (the one Caddy
appends); earlier entries are client-controlled and ignored. Interview and lead
endpoints are not rate limited (they never touch the model), but bodies are capped
at 8 KB and every field is length-clamped.

## Leads

Validated server-side: name required, email shape checked, consent must be literal
`true`. On insert the service spawns
`~/.local/bin/fleet-alert "WEBAI LEAD #<id>: <name> <email> segment=<s> timeline=<t>"`
and stores the row locally. The alert lane follows fleet policy (dam user manager
sets `FLEET_ALERT_TELEGRAM=1`, so pages go to the dedicated alert bot; the local
copy lands in `~/.local/state/fleet-alert.log`).

## CORS

Allow-list: `https://www.jumex.org`, `https://jumex.org`, `https://preview.jumex.org`
(override with `WEBAI_ALLOWED_ORIGINS`). `POST, OPTIONS`, `Content-Type` only.
Same-origin requests from jumex.org need no CORS at all; the headers exist for the
preview origin.

## Operate

```sh
systemctl --user status webai
systemctl --user restart webai
journalctl --user -u webai -n 50 --no-pager
curl -s 127.0.0.1:9096/health
```

The service runs with `ProtectSystem=strict`, `ProtectHome=read-only`,
`ReadWritePaths=~/.local/state`, `NoNewPrivileges=yes`, `UMask=0077`.

## Tests (2026-12-04)

```
POST /api/webai/interview {"answers":{"segment":"small business","problem":"documents"}}
  → {"ok":true,"id":1,"received":2,"summary":"A small business that needs documents. Timeline: not stated.","next":"lead"}

POST /api/webai/chat {"message":"What does a home AI setup include?"}
  → HTTP 200, 3.29 s, reply received (93 words), fallback false

6 rapid chat calls from one IP → 200,200,200,200,200,429 (error rate_minute)
two concurrent calls → one live reply, one instant {"fallback":true,"reason":"busy"}

POST /api/webai/lead (test row) → {"ok":true,"id":1,...}
  sqlite row: 1|Sandbox Test|sandbox-test@jumex.org|owner|Test Co|small business|document search|1-3 months|1
  alert line: 2026-12-04T22:05:41-06:00 WEBAI LEAD #1: Sandbox Test <sandbox-test@jumex.org> segment=small business timeline=1-3 months

GET https://www.jumex.org/sandbox.html → 200
GET https://www.jumex.org/webai-api/health → {"ok":true,...}
```
