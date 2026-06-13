# Python Script Template

This sample repo contains a fresh Python starter project for VS Code.
It includes a minimal entrypoint, a test folder, and VS Code launch/test settings.

## Setup

1. Open this folder in VS Code.
2. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install test dependencies:

   ```bash
   pip install -r dev-requirements.txt
   ```

4. Select the interpreter from `.venv/bin/python` using **Python: Select Interpreter**.

## Run

- Use the Run button in VS Code to launch `main.py`, or:

  ```bash
  python main.py
  ```

## Test

- Run tests with:

  ```bash
  pytest
  ```

## Files you can use

- `main.py` - main entrypoint with a simple date example
- `tests/test_date_time.py` - example pytest test file
- `.vscode/launch.json` - debugger launch configuration
- `.vscode/settings.json` - Python test settings for VS Code
- `requirements.txt` - runtime dependencies (currently empty)
- `dev-requirements.txt` - developer/test dependencies


