# Changelog

Each GitHub release uses the section for its version below.

## 1.0.3 — 2026-12-19

- Updated FastAPI, HTTPX2, OpenTelemetry, Protobuf and other Python dependencies.
- Our development Compose stack now uses PostgreSQL 19. Strumline still
  supports PostgreSQL 18, and we recommend upgrading to PostgreSQL 19.
- Updated Loki to 3.7.11, Prometheus to 3.17.0 and Grafana to 13.4.0 in the
  development Compose stack.

## 1.0.2 — 2026-12-02

- Switched the Strumline container from Python 3.14 to 3.15.
- Updated FastAPI to 0.165.0, HTTPX2 to 2.16.2 and Pydantic to 2.14.4.
- Updated Loki to 3.7.10 and Grafana to 13.3.1 in the development Compose stack.

## 1.0.1 — 2026-11-06

- Added a production Compose example that uses the published Strumline image
  and connects to an external PostgreSQL database.
- Simplified the production setup instructions and added a separate quickstart.
- Updated the development Compose stack to Loki 3.7.9, Prometheus 3.16.0
  and Grafana 13.3.0.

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
  [Benchmarks and methodology](https://github.com/Linguisto/strumline/blob/v1.0.0/docs/benchmarks.md).

### Install and first event

- [Quickstart](https://github.com/Linguisto/strumline/blob/v1.0.0/README.md#quickstart) — `make up`, then create a project and app.
- [Send logs](https://github.com/Linguisto/strumline/blob/v1.0.0/README.md#send-logs) — submit the sample and confirm it in Loki
  (the five-minute smoke test).

### Upgrade

- This is the first release; there is no prior version to upgrade from.
- Preserve `APP_KEY` across restarts and upgrades — changing it invalidates the
  hashes of existing ingestion tokens. See
  [Production deployment and recovery](https://github.com/Linguisto/strumline/blob/v1.0.0/docs/production.md).
