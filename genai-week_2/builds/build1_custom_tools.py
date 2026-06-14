import re
import json


def read_file(path):
    try:
        with open(path, "r") as f:
            return f.read()
    except Exception as e:
        return str(e)


def write_file(path, content):
    try:
        with open(path, "w") as f:
            f.write(content)

        return "File written successfully"

    except Exception as e:
        return str(e)


def parse_tool_call(response_text):

    match = re.search(
        r"<tool_call>(.*?)</tool_call>",
        response_text,
        re.DOTALL
    )

    if not match:
        return None

    try:
        tool_json = json.loads(
            match.group(1)
        )

        return (
            tool_json["name"],
            tool_json["arguments"]
        )

    except Exception:
        return None


def dispatch(name, arguments):

    if name == "read_file":

        return read_file(
            arguments["path"]
        )

    elif name == "write_file":

        return write_file(
            arguments["path"],
            arguments["content"]
        )

    return "Unknown tool"


def run_agent():

    print("\nBuild 1 Custom Tool Parser")
    print("Type a tool call.")
    print("Type 'exit' to quit.\n")

    while True:

        response = input("Tool Call: ")

        if response.lower() == "exit":
            break

        result = parse_tool_call(
            response
        )

        if result is None:

            print(
                "<tool_response>Invalid tool call</tool_response>"
            )

            continue

        name, arguments = result

        output = dispatch(
            name,
            arguments
        )

        print(
            f"<tool_response>{output}</tool_response>"
        )


if __name__ == "__main__":
    run_agent()