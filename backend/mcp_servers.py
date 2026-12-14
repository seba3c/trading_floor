import os

from agents.mcp import MCPServerStdio, create_static_tool_filter
from dotenv import load_dotenv
from market import massive_api_key
from project_paths import BACKEND_DIR, DATA_DIR

load_dotenv(override=True)

tavily_env = {"TAVILY_API_KEY": os.getenv("TAVILY_API_KEY")}
TIMEOUT = 120

# The market data server for the trader.
# With a key, hand the agent Massive's own market data server, run locally over stdio.
# Without one, use our market server, which serves simulated prices.
if massive_api_key:
    market_params = {
        "command": "uvx",
        "args": [
            "--with",
            "mcp<2",
            "--from",
            "git+https://github.com/massive-com/mcp_massive@v0.10.0",
            "mcp_massive",
        ],
        "env": {"MASSIVE_API_KEY": massive_api_key},
    }
else:
    market_params = {
        "command": "uv",
        "args": ["run", "-m", "market_server"],
        "cwd": str(BACKEND_DIR),
    }


def trader_mcp_servers() -> list[MCPServerStdio]:
    """The trader's MCP servers: our Accounts server, Push Notification and Market data."""
    params = [
        {
            "command": "uv",
            "args": ["run", "-m", "accounts_server"],
            "cwd": str(BACKEND_DIR),
        },
        {
            "command": "uv",
            "args": ["run", "-m", "push_server"],
            "cwd": str(BACKEND_DIR),
        },
        market_params,
    ]
    return [MCPServerStdio(p, client_session_timeout_seconds=TIMEOUT) for p in params]


def researcher_mcp_servers(name: str) -> list[MCPServerStdio]:
    """The researcher's MCP servers: Fetch, Tavily web search and Memory.

    Tavily's server offers several tools; we restrict it to web search so the
    researcher reaches for plain search rather than its heavier crawl or deep-research tools.
    """
    fetch = MCPServerStdio(
        {"command": "uvx", "args": ["--with", "mcp<2", "mcp-server-fetch"]},
        client_session_timeout_seconds=TIMEOUT,
    )
    search = MCPServerStdio(
        {"command": "npx", "args": ["-y", "tavily-mcp@latest"], "env": tavily_env},
        client_session_timeout_seconds=TIMEOUT,
        tool_filter=create_static_tool_filter(allowed_tool_names=["tavily_search"]),
    )
    (DATA_DIR / "memory").mkdir(parents=True, exist_ok=True)
    memory = MCPServerStdio(
        {
            "command": "npx",
            "args": ["-y", "mcp-memory-libsql"],
            "cwd": str(DATA_DIR),
            "env": {"LIBSQL_URL": f"file:./memory/{name}.db"},
        },
        client_session_timeout_seconds=TIMEOUT,
    )
    return [fetch, search, memory]
