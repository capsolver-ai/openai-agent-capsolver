# OpenAI Agents SDK + CapSolver MCP examples

[![Demo repository](https://img.shields.io/badge/type-runnable%20demo-0A7BBB)](#repository-scope)
[![CI](https://github.com/capsolver-ai/openai-agent-capsolver/actions/workflows/ci.yml/badge.svg)](https://github.com/capsolver-ai/openai-agent-capsolver/actions/workflows/ci.yml)
[![License: ISC](https://img.shields.io/badge/license-ISC-green.svg)](LICENSE)

Run an OpenAI agent that checks the CapSolver balance or reads a bundled inventory label through MCP.

> Examples only: this repository does not publish an additional Python library.

## Repository scope

The demo uses OpenAI Agents SDK function tools. Each run exposes one action and connects to CapSolver over standard input and output (stdio) using `MCPServerStdio`.

## Quick start

Use Python 3.11 or later and a CapSolver API key. The agent also needs an OpenAI key and a model that supports tool calls. Run these commands in a macOS or Linux shell.

```bash
git clone https://github.com/capsolver-ai/openai-agent-capsolver.git
cd openai-agent-capsolver
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Export `CAPSOLVER_API_KEY`, `OPENAI_API_KEY`, and `OPENAI_MODEL` in the same shell. See [`.env.example`](.env.example) for the variable names.

Run `python examples/quickstart.py` to check the balance. Add `--read-label` to recognize a label. Both modes call the model. Label recognition may also incur a CapSolver charge.

## Troubleshooting

If the MCP server does not start, tools are missing, or you run into authentication or task errors, see the [CapSolver MCP troubleshooting guide](https://docs.capsolver.com/en/guide/mcp/troubleshooting/).

## Key integration code

```python
@function_tool(failure_error_function=None)
async def get_capsolver_balance() -> str:
    """Read the CapSolver account balance."""
    return str(await account_balance(client))
```

See [`examples/quickstart.py`](examples/quickstart.py) for the complete example.

## Project layout

```text
examples/quickstart.py   OpenAI agent, runner, and function tools
examples/label_flow.py   MCP setup and result handling
requirements.txt         OpenAI Agents SDK and MCP dependencies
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
