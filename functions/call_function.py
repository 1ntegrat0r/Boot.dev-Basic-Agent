import os
import argparse
import json
from collections.abc import Callable
from dotenv import load_dotenv
from openai import OpenAI
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

# Constants
current_model = "tencent/hy3:free"
# Alternatives
# openrouter/free
# nvidia/nemotron-3-ultra-550b-a55b:free

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories, the tool is called "get_files_info"
- Read file contents, the tool is called "get_file_content"
- Run Python files (for instance tests) with optional arguments, the tool is called "run_python_file"
- Write or overwrite files, the tool is called "write_file"

Match the selection of the tool to the user request.
Use run_python_file when the user asks to run or execute a Python file.
Use get_file_content when the user asks to read or view a file.
Use get_files_info when the user asks to list a directory.
Use write_file when the user asks to write/create/overwrite a file.
If a request maps directly to one function, prefer that single function.

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it >
"""

available_functions = [schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file]

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("No Api-Key was found!")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

function_map: dict[str, Callable[..., str]] = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}


def ask_for_function(client: OpenAI, messages: list):
    response = client.chat.completions.create(
        model = current_model,
        messages = messages,
        tools = available_functions
    )
    msg = response.choices[0].message
    if msg.tool_calls:
        for tool_call in msg.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            print(f"Calling function: {tool_call.function.name}({function_args})")
#    else:
#        print(f"Response: {response.choices[0].message.content}")
    return response

def call_function(tool_call, verbose: bool = False) -> dict:
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments or "{}")
    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")
    if function_name not in function_map:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }
    function_args["working_directory"] = "./calculator"
    result = function_map[function_name](**function_args)
    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result,
    }
