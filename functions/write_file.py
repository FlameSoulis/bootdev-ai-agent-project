import os
from config import *
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the specified content to specified file, constrained to the working directory. Contents will overwrite original file's contents.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the desired file to read the contents of.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written to file.",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
	try:
		full_path = os.path.join(working_directory, file_path)
		real_path = os.path.abspath(full_path)
		real_working_path = os.path.abspath(working_directory)
		if not real_path.startswith(real_working_path):
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
		with open(real_path, "w") as f:
			f.write(content)
		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
	except Exception as e:
		return f"Error: {str(e)}"