import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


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

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages
    )
    print(response.text)
    if(BE_VERBOSE):
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
