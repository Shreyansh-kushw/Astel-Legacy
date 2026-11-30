import argparse

parser = argparse.ArgumentParser(description="Endpoint of communication with Astel. Pass your prompt and agent to use.")

parser.add_argument("-p", help="Input prompt to be run by the agent.")
parser.add_argument("--agent",default="gemini", help="Agent to be used to run the prompt.")

args = parser.parse_args()

print("Prompt:", args.p)
print("Agent:", args.agent)