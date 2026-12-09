import argparse
import asyncio
import os

from agents import Agent, ModelSettings, Runner, function_tool, set_tracing_disabled
from agents.mcp import MCPServerStdio
from label_flow import account_balance, matches_label, new_request, pick_label, read_label, required, server_params


async def main(recognize=False):
    _, model = required("OPENAI_API_KEY", "OPENAI_MODEL")
    set_tracing_disabled(True)
    async with MCPServerStdio(name="CapSolver MCP", params=server_params(),
                              client_session_timeout_seconds=90) as client:
        sample, request_id = pick_label(), new_request()
        record = None

        @function_tool(failure_error_function=None)
        async def read_inventory_label() -> str:
            """Read the bundled inventory label selected for this run."""
            nonlocal record
            if record is None:
                record = await read_label(client, sample, request_id)
            return record["text"]

        @function_tool(failure_error_function=None)
        async def get_capsolver_balance() -> str:
            """Read the CapSolver account balance."""
            return str(await account_balance(client))

        agent = Agent(name="Inventory assistant", model=model,
                      tools=[read_inventory_label if recognize else get_capsolver_balance],
                      model_settings=ModelSettings(tool_choice="required", parallel_tool_calls=False),
                      tool_use_behavior="stop_on_first_tool")
        prompt = "Read the inventory label." if recognize else os.getenv("DEMO_PROMPT", "Check my CapSolver balance.")
        result = await Runner.run(agent, prompt, max_turns=2)
        if recognize:
            if not record or not matches_label(record["text"], sample):
                raise RuntimeError("The recognized label did not match the source image.")
            print("State:", record["state"], "execution_mode:", record["execution_mode"], "Text:", record["text"])
        else:
            print("CapSolver balance:", result.final_output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--read-label", action="store_true", help="Submit one bundled label for live recognition.")
    asyncio.run(main(parser.parse_args().read_label))
