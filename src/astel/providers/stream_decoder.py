import json

def handle_event(event: dict, output: list):
    """Handles the event objects"""
    
    event_type = event.get("event") 

    if event_type == "init":
        init = event.get(event_type, {})
        print("\n[ASTEL] Agent initialized.", flush=True)
        print(f"[ASTEL] Current Working Directory: {init.get("cwd")}", flush=True)
    
    elif event_type == "step_update":

        step_update = event.get(event_type, {})

        step_type = step_update.get("step_type")
        state = step_update.get("state")

        if step_type == "agent_response":
            text_delta = step_update.get("text_delta")

            if text_delta:
                print(text_delta, end="", flush=True)
                output.append(text_delta)
            
            elif state == "DONE":
                usage = step_update.get("usage", {})

                if usage:
                    print(f"""\n[TOKENS] Total Tokens: {usage.get("total_tokens")}\n""", flush=True)
            
        elif step_type == "tool":
            tool_info = step_update.get("tool_info", {})
            state = step_update.get("state")

            if tool_info:
                tool_name = tool_info.get("name", "unknown")

                if state == "ACTIVE":
                    print(f"\n\n[TOOL] {tool_name}", flush=True)

                    parameters = tool_info.get("parameters", {})

                    for key, value in parameters.items():
                        print(f"{key} : {value}", flush=True)
                
                elif state == "DONE":

                    output = tool_info.get("output", "NULL")
                    print(f"\n[TOOL COMPLETED] {tool_name}", flush= True)
                    print(f"Output: {output}", flush= True)
    ...

async def read_stream(stream, prefix: str, output: list):
    """Parses the oncoming streaming-json responses from coding agents."""

    decoder = json.JSONDecoder()
    buffer = ""

    while line := await stream.readline():

        decoded = line.decode("utf-8", errors="replace").rstrip()

        if not decoded:
            continue

        buffer += decoded + "\n"

        while buffer.strip():

            start = len(buffer) - len(buffer.lstrip())

            try:
                event, end = decoder.raw_decode(buffer, start)
            
            except json.JSONDecodeError:
                break

            handle_event(event, output)
            buffer = buffer[end:]
    
    if buffer.strip():
        print(f"[WARNING] Incomplete JSON: {buffer}")
