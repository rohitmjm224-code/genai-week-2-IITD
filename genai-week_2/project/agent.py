import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from tools import web_search, web_fetch

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for information about a topic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query"
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "web_fetch",
            "description": "Fetch and extract the text content of a webpage.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "URL of webpage"
                    }
                },
                "required": ["url"]
            }
        }
    }
]


def dispatch(tool_call):

    try:

        name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        if name == "web_search":

            return web_search(
                arguments["query"]
            )

        elif name == "web_fetch":

            return web_fetch(
                arguments["url"]
            )

        return f"Unknown tool: {name}"

    except Exception as e:

        return f"Tool Error: {e}"


def run_agent(question):

    messages = [
        {
            "role": "system",
            "content": """
You are an AI research assistant.

Your responsibilities:
1. Search the web when information is needed.
2. Read webpages when necessary.
3. Use tool results as evidence.
4. Never invent facts.
5. Prefer verified information.
6. Cite sources when possible.

Think step-by-step and gather information before answering.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    MAX_ITERATIONS = 10

    for _ in range(MAX_ITERATIONS):

        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=messages,
            tools=TOOLS,
            temperature=0.3
        )

        message = response.choices[0].message

        if message.tool_calls:

            messages.append(message)

            for tool_call in message.tool_calls:

                result = dispatch(tool_call)

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result)
                    }
                )

        else:

            return (
                message.content
                or "No response generated."
            )

    return "Maximum iteration limit reached."


if __name__ == "__main__":

    question = input(
        "Research Question: "
    )

    answer = run_agent(question)

    print("\nAnswer:\n")
    print(answer)