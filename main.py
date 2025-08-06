import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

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


def main():
    # Do we actually have a param?
    if(len(sys.argv) == 1):
        print("Please include message")
        sys.exit(1)
    args = sys.argv[1:]
    # Should we be verbose?
    BE_VERBOSE = False
    if(args[-1] == "--verbose"):
        BE_VERBOSE = True
        args = args[:-1]

    user_prompt = " ".join(args)
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
    )

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=config
    )
    if response.function_calls:
        for function_call_part in response.function_calls:
            # print(f"Calling function: {function_call_part.name}({function_call_part.args})")
            function_call_result = call_function(function_call_part, BE_VERBOSE)
            if(BE_VERBOSE):
                print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        print("No function calls generated!")
    # print(response.text)
    if(BE_VERBOSE):
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
