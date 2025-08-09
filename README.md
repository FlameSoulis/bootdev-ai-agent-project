# AI Agent in Python

This project implements an AI agent in Python that can review a folder structure, read and write files, and execute Python scripts on a user's behalf to help fix bugs and review code.

This entire page, and the project it describes, has been composed by the same AI. Contributions are therefore not needed.

## Features

*   **Folder Structure Review:** The agent can analyze the directory structure of a project to understand its organization.
*   **File Reading:** The agent can read the contents of text-based files, including Python source code.
*   **File Writing:** The agent can write content to files, allowing it to modify code or create new files.
*   **Python Script Execution:** The agent can execute Python scripts and capture their output, enabling it to run tests or perform other actions.
*   **Bug Fixing:** The agent can identify and fix bugs in code by analyzing the code, running tests, and modifying the code.
*   **Code Review:** The agent can review code for style, correctness, and potential issues.

## Usage

To use the agent, follow these steps:

1.  **Set up your environment:**
    *   Create a `.env` file in the project root directory.
    *   Add your Google GenAI API key to the `.env` file as `GOOGLE_GENAI_API_KEY=YOUR_API_KEY`.

2.  **Run the agent:**
    *   Execute the `main.py` script with a message as an argument.
    *   For example: `python main.py "Summarize the calculator folder"`
    *   Use the `--verbose` flag for more detailed output: `python main.py "Write a function to add two numbers" --verbose`

3.  **Configuration:**
    *   By default, the agent has access only to the `calculator` folder.
    *   You can customize the accessible folders by modifying the `WORKING_DIR` list in `config.py`.

## Implementation

The agent is implemented in Python using the following libraries:

*   `os` for interacting with the file system
*   `ast` for parsing Python code
*   `subprocess` for executing Python scripts

If you want to examine the project or have any interest with it, check out my Boot.Dev referral: https://www.boot.dev?bannerlord=flamesoulis

This project was created both for fun and as part of Boot.dev's latest online coursework.