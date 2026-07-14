import os
import subprocess
import sys

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    try:
        command = [sys.executable, target_file]
        if args:
            command.extend(args)
        result = subprocess.run(
            command,
            cwd = working_dir_abs,
            capture_output = True,
            text = True,
            timeout = 30,
        )

        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        else:
            if result.stdout:
                output.append(f"STDOUT: {result.stdout}")
            if result.stderr:
                output.append(f"STDERR: {result.stderr}")
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the python file found via file_path, passing the arguments listed in args to it. The path is given relative to the working directory",
        "parameters": {
            "required": ["file_path"],
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to a python file the function should run, relative to the working directory (default is the working directory)",
                },
                "args": {
                    "type": "array",
                    "description": "A list of arguments passed to the python file",
                    "items": {
                        "type": "string",
                        "description": "Arguments to the python file this function runs",
                    },
                },
            },
        },
    },
}
