# Trading Floor

Run backend commands from `backend/`. `uv` finds the project configuration in the
repository root.

```sh
cd backend
uv run uvicorn api:app --port 8000
```

In another terminal, run `uv run -m trading_floor` from `backend/` to start the
trading loop.

## Local data

The backend stores accounts in `data/accounts.db` and MCP memory in
`data/memory/`, relative to the repository root. It creates these directories
as needed.

To keep existing data from an earlier checkout, stop the backend and its MCP
processes before copying the old `accounts.db` and `memory/` to those locations.
Copy any SQLite sidecar files alongside their databases. Keep the originals and
skip any destination that already contains data until you decide which copy to
keep.
