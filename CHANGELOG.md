# Changelog

All notable changes to Strumline are documented through GitHub releases. The
release workflow generates per-commit notes from Conventional Commits with
`git-cliff`; the human-readable summary for each release lives below.

## 1.0.3 — 2026-12-19

**Compose upgrade:** The bundled PostgreSQL image changed from 18 to 19. Back up existing databases and migrate the PostgreSQL 18 cluster before starting PostgreSQL 19 with existing data. Keep the image pinned to PostgreSQL 18 until migration is complete.

- Updated FastAPI, HTTPX2, OpenTelemetry, Protobuf and other Python dependencies.
- Updated Loki to 3.7.11, Prometheus to 3.17.0 and Grafana to 13.4.0.
- Refreshed the Python 3.15 base image and GitHub Actions.

## 1.0.0 — 2026-10-01

First stable release: a best-effort structured-logs collector that accepts
OTLP/HTTP, resolves a project and app from an ingestion token, batches events,
and delivers them to a replaceable sink (Loki in v1).

### Capabilities

- OTLP/HTTP logs at `POST /v1/logs` — JSON and Protobuf, optional gzip, single
  records or batches, with app-token routing and resource/scope/record
  preservation.
- Control plane for projects, apps, and ingestion tokens via CLI and the
  runtime-gated admin REST API. Token keys are shown once at creation.
- One image, three containers (`api`, `ingest`, `processor`) with a read-only
  ingest database role, integrated `/metrics`, and a `strumline doctor`
  read-only diagnostic.

### Intentional limitations

- An OTLP `200` acknowledges **in-memory admission, not durable delivery**.
  Process, IPC, or exhausted-retry failures may drop accepted records, and
  retries may produce duplicate event IDs. Queue saturation returns retryable
  `503` with no admission.
- v1 ships the `null` and `loki` sinks only. Per-app routing, fan-out, durable
  storage, replay, OTLP/gRPC, traces, and metrics are post-v1 (see the roadmap).
- Published throughput/latency numbers measure HTTP receipt-to-enqueue with
  in-process transport, not end-to-end sink delivery. See
  [Benchmarks and methodology](docs/benchmarks.md).

### Install and first event

- [Quickstart](README.md#quickstart) — `make up`, then create a project and app.
- [Send logs](README.md#send-logs) — submit the sample and confirm it in Loki
  (the five-minute smoke test).

### Upgrade

- This is the first release; there is no prior version to upgrade from.
- Preserve `APP_KEY` across restarts and upgrades — changing it invalidates the
  hashes of existing ingestion tokens. See
  [Production deployment and recovery](docs/production.md).
