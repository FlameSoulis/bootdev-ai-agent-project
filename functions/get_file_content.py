import os
from .config import *

def get_file_content(working_directory, file_path):
	try:
		full_path = os.path.join(working_directory, file_path)
		real_path = os.path.abspath(full_path)
		real_working_path = os.path.abspath(working_directory)
		if not real_path.startswith(real_working_path):
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
		if not os.path.isfile(real_path):
			return f'Error: File not found or is not a regular file: "{file_path}"'
		# Glasses, QUICK!
		with open(real_path, "r") as f:
		    return_string = f.read(MAX_CHARS)
		    if len(f.read(1)) > 0:
		    	return_string += f'[...File "{file_path}" truncated at 10000 characters]'
		return f"{return_string}"
	except Exception as e:
		return f"Error: {str(e)}"