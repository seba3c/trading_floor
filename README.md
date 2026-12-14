# Trading Floor with the OpenAI Agents SDK

Trading Floor is a stock trading simulator built with the OpenAI Agents SDK and
MCP tools. Four autonomous AI traders research stocks, make simulated trades,
and rebalance their portfolios according to different strategies. A web dashboard
lets you compare their returns and review their trades and activity.

The app runs locally and can use simulated stock prices or market data from Massive.

> **Lab / experimentation project.** This repository is a learning project for
> exploring how autonomous agents research stocks, make trading decisions, and
> manage simulated portfolios.
>
> It is based on [Week 6 of Ed Donner’s Master AI Agentic Engineering course](https://github.com/ed-donner/agents/tree/main/6_mcp).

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
