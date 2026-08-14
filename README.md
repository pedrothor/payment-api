# payment-api

FastAPI service that manages payment intents and their status lifecycle. Consumed by [payment-webhook-processor](https://github.com/pedrothor/payment-webhook-processor) via `PATCH /payments/{id}/status`.

## Endpoints

- `POST /payments` — Create a new payment intent (returns checkout URL)
- `GET /payments/{id}` — Fetch payment by id
- `PATCH /payments/{id}/status` — Update status (called by the webhook processor)
- `GET /health` — Health check

## Run

```
pip install -r requirements.txt
uvicorn main:app --reload
```

## Shared contract

The enum `PaymentStatus` (values `PENDING`, `PAID`, `FAILED`, `REFUNDED`, `EXPIRED`) is duplicated in `payment-webhook-processor` with the same values. Both repos also share the `PaymentUpdate` schema shape.

## Indexed by graphifyy-mcp

Part of a two-repo demo consumed by [graphifyy-mcp-persistent-based-context](https://github.com/pedrothor/graphifyy-mcp-persistent-based-context). Cross-repo search (e.g. `search_symbol("PaymentStatus")`) demonstrates how the MCP surfaces relationships that don't come from imports.
