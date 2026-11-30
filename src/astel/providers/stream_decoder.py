async def read_stream(stream, prefix: str, collected_lines: list):
    while True:
        line = await stream.readline()
        if not line:
            break

        decoded = line.decode("utf-8", errors="replace").rstrip()
        collected_lines.append(decoded)

        print(f"{prefix}:{decoded}")