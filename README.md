# OpenAI Agents SDK + CapSolver Agent examples


> [!IMPORTANT]
> **Legacy integration examples.** This repository uses the retired `capsolver-agent` / `capsolver-core` packages. The examples below are historical references, not the current installation path.
>
> For new integrations, use the standalone [CapSolver MCP server](https://github.com/capsolver-ai/capsolver-mcp) and the current [Getting Started](https://docs.capsolver.com/en/guide/mcp/getting-started/), [Tools & Coverage](https://docs.capsolver.com/en/guide/mcp/tools-and-coverage/), and [Troubleshooting](https://docs.capsolver.com/en/guide/mcp/troubleshooting/) guides.
>
> `capsolver-mcp` is not a drop-in replacement for the Python imports shown below. These framework examples still need migration and validation before use with the new MCP server.


[![Demo repository](https://img.shields.io/badge/type-runnable%20demo-0A7BBB)](#repository-scope)
[![CI](https://github.com/capsolver-ai/openai-agent-capsolver/actions/workflows/ci.yml/badge.svg)](https://github.com/capsolver-ai/openai-agent-capsolver/actions/workflows/ci.yml)
[![License: ISC](https://img.shields.io/badge/license-ISC-green.svg)](LICENSE)

Runnable OpenAI Agents SDK examples using the official `capsolver-agent` (retired) executor.

> Examples only: this repository does not publish an additional Python library.

## Repository scope

The demo uses OpenAI Agents SDK function tools as a thin framework boundary. Tool execution, schemas, supported CAPTCHA types, retries, and errors remain centralized in CapSolver Agent and Core.

## Quick start

```bash
git clone https://github.com/capsolver-ai/openai-agent-capsolver.git
cd openai-agent-capsolver
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Export [`.env.example`](.env.example) values, then run `python examples/quickstart.py`.

## Key integration code

```python
from agents import Agent, function_tool
from capsolver_agent import create_executor

capsolver = create_executor()

@function_tool
async def get_capsolver_balance() -> str:
    return str(await capsolver.execute("get_balance", {}))

agent = Agent(name="CapSolver demo", tools=[get_capsolver_balance])
```

See [`examples/quickstart.py`](examples/quickstart.py) for the complete runner flow and a solve tool.

## Project layout

```text
examples/quickstart.py   OpenAI agent, runner, and function tools
requirements.txt         Shared SDK repositories plus openai-agents
tests/test_demo.py        Offline validation
.github/workflows/ci.yml  Demo checks
```

## Documentation

- [Current MCP documentation](https://docs.capsolver.com/en/guide/mcp/overview/)
- [OpenAI Agents SDK tools](https://openai.github.io/openai-agents-python/tools/)
- [Running OpenAI agents](https://openai.github.io/openai-agents-python/running_agents/)

## Responsible use

Use the example only for lawful, user-authorized workflows that respect target-site terms. Never commit API keys or private target data.

## Contributing, support, and license

See [CONTRIBUTING.md](CONTRIBUTING.md), [SUPPORT.md](SUPPORT.md), and [SECURITY.md](SECURITY.md). Licensed under the [ISC License](LICENSE).

OpenAI and the OpenAI Agents SDK are third-party to this repository. This project is maintained by CapSolver and is not affiliated with or endorsed by OpenAI.
