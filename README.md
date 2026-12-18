# ARA 1766 — Equestrian Training Log

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Gaits, weekly load and horse care in one arena-side log.**

## What it does

Riding sessions by gait, weekly load and care checklist — local and private. Enter the numbers in the web UI or a JSON file; the core computes the summary, a recommendation and the chart — all locally, standard library only, zero dependencies.

## Demo (deterministic, offline)

```text
weekly_min 176 min
load_week 296
care_pct 88%
balance 81
session_min 44 min
walk_share 45%
trot_share 41%
canter_share 14%
recommendation @rec_balanced
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

```sh
./bin/ara1766 demo
./bin/ara1766 log exemplo/sessoes.json
./bin/ara1766 grafico assets/grafico.svg
./bin/ara1766 serve   # http://127.0.0.1:17660
```

The interface is trilingual (EN/PT/ES) with a visible selector; English is the default and the choice is saved in localStorage.

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agente":"ara1766","porta":17660}` |
| `GET /api/demo` | Deterministic demo result |
| `POST /api/log` | JSON input (see `exemplo/sessoes.json`) → summary JSON |

## Tests

```sh
make check   # tests + deterministic chart diff + demo + example
```

## Privacy

The server binds only to `127.0.0.1:17660`. No external network, no CDN, no telemetry; your numbers never leave this machine.

## Honest limits

Load points are a simple bookkeeping heuristic, not a veterinary or conditioning prescription. Watch the horse, not only the numbers.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
