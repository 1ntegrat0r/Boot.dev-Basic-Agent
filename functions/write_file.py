import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not valid_target_file:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    else:
        try:
            os.makedirs(os.path.dirname(target_file), exist_ok=True)
            with open(target_file, "w") as f:
                f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except Exception as e:
            return(f"Error: {e}")

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes the argument content into the file found by accessing the file_path argument, overwriting whatever content was the before. The path is given relative to the working directory",
        "parameters": {
            "required": ["file_path", "content"],
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to a file the function should write into, relative to the working directory (default is the working directory)",
                },
                "content": {
                    "type": "string",
                    "description": "The content this function will write into the file found under file_path. It will overwrite the previous content",
                },
            },
        },
    },
}
