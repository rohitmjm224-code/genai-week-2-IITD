import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def get_weather(city, unit):
    return f"The weather in {city} is 30° {unit}"


def calculate(expression):
    try:
        return str(eval(expression))
    except Exception as e:
        return str(e)


tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate a mathematical expression",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string"
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get weather information for a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string"
                    },
                    "unit": {
                        "type": "string",
                        "enum": ["C", "F"]
                    }
                },
                "required": ["city", "unit"]
            }
        }
    }
]


def dispatch(tool_call):

    name = tool_call.function.name

    arguments = json.loads(
        tool_call.function.arguments
    )

    if name == "calculate":
        return calculate(
            arguments["expression"]
        )

    elif name == "get_weather":
        return get_weather(
            arguments["city"],
            arguments["unit"]
        )

    return "Unknown tool"


def run_agent(user_message):

    messages = [
        {
            "role": "user",
            "content": user_message
        }
    ]

    MAX_ITERATIONS = 10

    for _ in range(MAX_ITERATIONS):

        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=messages,
            tools=tools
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

            return message.content

    return "Maximum iterations reached."


if __name__ == "__main__":

    question = input("Ask something: ")

    answer = run_agent(question)

    print("\nAnswer:")
    print(answer)