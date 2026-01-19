# Terminal Chatbot (Gemini-ready)

#### Video Demo  
[Click here to watch the demo](https://youtu.be/Z0AW6FP4pIc)

---

## Project Description

This project is a **command-line chatbot** built in Python. It currently uses **Google Gemini** through the `google-generativeai` package, takes user input in the terminal, sends it to the model, prints the AI response, and logs the conversation into a file.

It can also be extended to use **Gemini**, **DeepSeek**, or **Grok** APIs (see the “Model Providers” section below).

---

## Features

- Interactive **terminal-based chat interface**
- Integration with **Gemini 1.5 Flash** (current implementation)
- **Conversation logging** in `conversation.txt`
- Graceful exit with `exit`, `bye`, or `quit`
- Basic **error handling**

---

## Requirements

- Python 3.7+
- `google-generativeai` Python package

Install dependencies:

```bash
pip install google-generativeai
```

---

## Project Structure

```
final_project/
│
├── project.py          # Main chatbot script
├── conversation.txt    # Auto-generated log file (after running)
├── test_project.py     # Basic tests
└── README.md           # This file
```

---

## How It Works

1. Run the script in the terminal.
2. Type your message.
3. The input is sent to the model.
4. The response is printed and logged to `conversation.txt`.
5. Exit anytime with `bye`, `exit`, or `quit`.

---

## Key Functions (in `project.py`)

### `get_user_input()`
Reads user input from the terminal.

### `get_responses(user_input)`
Sends the prompt to the model and returns the response text.

### `log_convo(user_input, bot_res)`
Appends conversation to `conversation.txt`.

### `main()`
Runs the chat loop and exit logic.

---

## Model Providers (Gemini / DeepSeek / Grok)

This project **can use Gemini, DeepSeek, or Grok APIs**. Right now, the code is wired for Gemini, but you can swap the provider logic to use any of these services.

Typical provider setup steps:

1. Get an API key from the provider.
2. Store it securely (environment variable is recommended).
3. Update `get_responses()` to call the provider’s SDK or HTTP API.

---

## API Key Notice

Use your own API key and keep it private. Do **not** commit keys to GitHub.

```python
genai.configure(api_key="YOUR_API_KEY_HERE")
```

---

## Error Handling

If the API call fails (quota, network, invalid key), the bot returns an error string instead of crashing.

---

## How to Run

```bash
python project.py
```

---

## Example Interaction

```
🤖 Hello! I am your AI chatbot. Type 'bye' to exit.

You: What is Python?
Bot: Python is a high-level, interpreted programming language known for its readability...

You: bye
Bot: Goodbye!
```

---

## License

Educational use only.

---
