import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
	try:
		full_path = os.path.join(working_directory, directory)
		real_path = os.path.abspath(full_path)
		real_working_path = os.path.abspath(working_directory)
		if not real_path.startswith(real_working_path):
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
		if not os.path.isdir(real_path):
			return f'Error: "{directory}" is not a directory'
		# Get the list, bois!
		list_of_dir = os.listdir(real_path)
		file_list = []
		for filename in list_of_dir:
			filename_path = os.path.join(real_path, filename)
			is_dir = os.path.isdir(filename_path)
			file_size = os.path.getsize(filename_path)
			file_list.append(
				f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
			)
		return_string = "\n".join(file_list)
		return f"{return_string}"
	except Exception as e:
		return f"Error: {str(e)}"

def print_list_of_files(working_directory, directory="."):
	header = "Result for current directory:\n    " if(directory == ".") else f"Result for {directory} directory:\n    "
	return f"{header}{get_files_info(working_directory, directory)}"