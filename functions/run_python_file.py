import os, subprocess
from .config import *

def run_python_file(working_directory, file_path, args=[]):
	try:
		full_path = os.path.join(working_directory, file_path)
		real_path = os.path.abspath(full_path)
		real_working_path = os.path.abspath(working_directory)
		if not real_path.startswith(real_working_path):
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
		if not os.path.isfile(real_path):
			return f'Error: File "{file_path}" not found.'
		if not real_path.endswith(".py"):
			return f'Error: "{file_path}" is not a Python file.'
		# Humans need not apply
		result = subprocess.run(
			["python", real_path] + args,
			cwd=real_working_path,
			capture_output=True, text=True, timeout=30
		)
		return_string = f"STDOUT: {result.stdout}\n STDERR: {result.stderr}\n"
		if result.returncode != 0:
			return_string += f"Process exited with code {result.returncode}"
		else:
			return_string += "No output produced."
		return return_string
	except Exception as e:
		return f"Error: executing Python file: {e}"