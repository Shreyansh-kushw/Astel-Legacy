import argparse
import shutil
import asyncio
import os

class AstelOrchestrator:

    def __init__(self, prompt: str, agent: str, cwd: str):

        self.prompt = prompt.lower()
        self.agent = agent.lower()
        self.cwd = cwd
    
    async def antigravity_orchestration(self, *args):
        """Orchestration for Antigravity CLI."""

        agy = shutil.which("agy")
        if not agy:
            raise RuntimeError("Antigravity CLI (agy) not found. Make sure it is installed and in path.")
        
        else:
            process = await asyncio.create_subprocess_exec(
                agy,
                *args,
                cwd=self.cwd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )

            # Continuosly consuming stderr and stdout to prevent deadlocking
            stdout_bytes, stderr_bytes = await process.communicate()

            # Decoding the stdout and stderr
            stdout = stdout_bytes.decode("utf-8", errors="replace")
            stderr = stderr_bytes.decode("utf-8", errors="replace")

            return process.returncode, stdout, stderr
    
    async def run_agent(self,):
        """To be the main entry point for the execution of the agent, with the provided prompt."""

        orchestration = getattr(self, f"{self.agent}_orchestration")
        args = ("-p", self.prompt, "--mode", "auto")
        output = await orchestration(*args)
        return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Endpoint of communication with Astel. Pass your prompt and agent to use.")

    parser.add_argument("-p", help="Input prompt to be run by the agent.")
    parser.add_argument("--agent",default="antigravity", help="Agent to be used to run the prompt.")
    parser.add_argument("-d", "--dir", default=os.getcwd(), help="Specify the working directory for the agent.")


    args = parser.parse_args()
    orchestrator = AstelOrchestrator(args.p, args.agent, args.dir)

    exit_code, output, error = asyncio.run(orchestrator.run_agent())

    print("Exit code:", exit_code)
    print("Output:\n", output)
    print("Errors:\n", error)
    