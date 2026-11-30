import argparse
import asyncio
import os
import shutil
from pathlib import Path

from astel.providers.stream_decoder import read_stream


class AstelOrchestrator:
    def __init__(self, prompt: str, agent: str, cwd: str):

        self.prompt = prompt.lower()
        self.agent = agent.lower()

        if not Path(cwd).is_dir():
            raise RuntimeError("No such directory:", cwd)

        self.cwd = cwd

    async def antigravity_orchestration(self, *args):
        """Orchestration for Antigravity CLI."""

        agy = shutil.which("agy")
        if not agy:
            raise RuntimeError(
                "Antigravity CLI (agy) not found. Make sure it is installed and in path."
            )

        else:
            process = await asyncio.create_subprocess_exec(
                agy,
                *args,
                "--output-format",
                "stream-json",
                cwd=self.cwd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )

            stdout_lines, stderr_lines = [], []

            await asyncio.gather(
                read_stream(process.stdout, "OUT", stdout_lines),
                read_stream(process.stderr, "ERR", stderr_lines),
            )

            await process.wait()

            return process.returncode, "\n".join(stdout_lines), "\n".join(stderr_lines)

    async def run_agent(
        self,
    ):
        """The main entry point for the execution of the agent, with the provided prompt."""

        orchestration = getattr(self, f"{self.agent}_orchestration")

        if not orchestration:
            raise ValueError("Invalid agent specified.")

        args = ("-p", self.prompt)
        output = await orchestration(*args)
        return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Endpoint of communication with Astel. Pass your prompt and agent to use."
    )

    parser.add_argument("-p", help="Input prompt to be run by the agent.")
    parser.add_argument(
        "--agent", default="antigravity", help="Agent to be used to run the prompt."
    )
    parser.add_argument(
        "-d",
        "--dir",
        default=os.getcwd(),
        help="Specify the working directory for the agent.",
    )

    args = parser.parse_args()
    orchestrator = AstelOrchestrator(args.p, args.agent, args.dir)

    exit_code, output, error = asyncio.run(orchestrator.run_agent())
    print("EXIT CODE:", exit_code)
