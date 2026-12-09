# OpenAI Agents SDK with CapSolver MCP

Use OpenAI Agents SDK with CapSolver MCP for account balance checks and inventory label recognition. The example starts the standalone CapSolver MCP server over standard input and output (stdio).

## Quick start

Use Python 3.11 or later in the Python 3 series. From a macOS or Linux shell:

```bash
git clone https://github.com/capsolver-ai/openai-agent-capsolver.git
cd openai-agent-capsolver
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

Export `CAPSOLVER_API_KEY` in your shell. Also set `OPENAI_API_KEY` and `OPENAI_MODEL` to use a model that supports tool calls. See [.env.example](.env.example) for the variable names. The script does not load that file automatically.

### Default run

Ask the model to call the balance tool. This is a read-only provider request. Model usage may incur charges.

```bash
.venv/bin/python examples/quickstart.py
```

### Live inventory example

The model calls a tool restricted to the bundled inventory image. The example checks the returned text against the image label. This mode submits a real image-recognition task and may incur a provider charge.

```bash
.venv/bin/python examples/quickstart.py --read-label
```

A successful recognition prints `State: ready`, `execution_mode: provider`, and the label text.

## How it works

The Agents SDK connects with MCPServerStdio. Each mode registers one function tool with the agent. The inventory action calls the MCP server, keeps the original request ID, and waits on the same task ID if the task is still processing. Tracing is disabled in this sample.

The live example uses ordinary printed labels. It does not verify third-party challenge acceptance. If a wait fails after a task ID is returned, check that task before starting another run.

## Files and support

- [Example files](examples/README.md)
- [Local tests](tests/)
- [CapSolver MCP getting started](https://docs.capsolver.com/en/guide/mcp/getting-started/)
- [Support](SUPPORT.md) and [contributing](CONTRIBUTING.md)
