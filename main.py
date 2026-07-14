import os
import argparse
import json
import sys
from collections.abc import Callable
from dotenv import load_dotenv
from openai import OpenAI
from functions.call_function import available_functions, ask_for_function, call_function, system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("No Api-Key was found!")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()

def main():
    messages =  [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": args.user_prompt},
        ]
    counter = 0
    while counter < 10:
        function_choice = ask_for_function(client, messages)
        msg = function_choice.choices[0].message
        messages.append(msg)
        if not msg.tool_calls:
            print(msg.content)
            sys.exit(0)
        for tool_call in msg.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            messages.append(result_message)
            if not result_message["content"]:
                raise Exception("No answer received")
            if args.verbose:
                print(f"-> {result_message['content']}")
        counter += 1
    if counter >= 10:
        print("The agent has not concluded its research!")
        sys.exit(1)

def generate_content(client: OpenAI, messages: list):
    response = client.chat.completions.create(
        model = current_model,
        messages = messages,
    )
    return response

def content_with_tokens(client: OpenAI, messages: list):
    response = generate_content(client, messages)
    prompt_tokens = response.usage.prompt_tokens
    completion_tokens = response.usage.completion_tokens
    if not response.usage:
        raise RuntimeError("Usage property of the response is empty!")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {completion_tokens}")
    print(f"Response: {response.choices[0].message.content}")
    return None

if __name__ == "__main__":
    main()


