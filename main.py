import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import *

from call_function import call_function, available_functions

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

If requested to perform an action, execute on the function call plan.
"""
BE_VERBOSE = False


def main():
    # Do we actually have a param?
    if(len(sys.argv) == 1):
        print("Please include message")
        sys.exit(1)
    args = sys.argv[1:]
    # Should we be verbose?
    if(args[-1] == "--verbose"):
        BE_VERBOSE = True
        args = args[:-1]

    user_prompt = " ".join(args)
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    try:
        response = generate_content(client, user_prompt)
        print(response)
    except Exception as e:
        print(f"Error: {e}")
        exit(1)

def generate_content(client, user_prompt):
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
    )

    iteration = 0
    while iteration != MAX_ITERATIONS:
        response = client.models.generate_content(
            model='gemini-2.0-flash-001',
            contents=messages,
            config=config
        )
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        if response.function_calls:
            for function_call_part in response.function_calls:
                function_call_result = call_function(function_call_part, BE_VERBOSE)
                if (
                    not function_call_result.parts
                    or not function_call_result.parts[0].function_response
                ):
                    raise Exception("empty function call result")
                if(BE_VERBOSE):
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                # print(type(function_call_result))
                messages.append(function_call_result)
        else:
            if(BE_VERBOSE):
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            return response.text
        iteration += 1

    raise Exception("Max tries attempted! Aborting")


if __name__ == "__main__":
    main()
