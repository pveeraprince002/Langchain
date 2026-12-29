# LangChain Groq Chat System

A lightweight Python wrapper around LangChain and Groq using a **Singleton design pattern** (`LLMMessageSystem`) to manage chat model initialization and handle different prompting styles (plain text, structured role messages, and prompt templates).

---

## Features

* **Singleton Pattern:** Ensures only one instance of the LLM client (`openai/gpt-oss-120b` via Groq) is initialized and reused across the application.
* **Environment Variable Management:** Automatically loads your `GROQ_KEY` from a `.env` file using `python-dotenv`.
* **Multiple Prompting Modes:**
  * `chatModel()`: Quick health-check test using a simple string prompt.
  * `chatModel_userPrompt()`: Supports structured conversations using LangChain's `SystemMessage` and `HumanMessage`.
  * `chatModel_promptTemplate()`: Accepts formatted `PromptTemplate` inputs.

---

## Prerequisites

* Python 3.9+
* A valid Groq API key ([Get one from GroqCloud](https://groq.com))

---

## Installation

1. **Clone or download** the repository to your local machine.

2. **Install the required dependencies:**
   ```bash
   pip install langchain langchain-groq langchain-core python-dotenv
   ```

3. **Configure your environment variables:**
   Create a `.env` file in the root directory of your project and add your Groq API key:
   ```env
   GROQ_KEY=gsk_your_actual_api_key_here
   ```

---

## Usage

Run the script directly from your terminal:

```bash
python your_script_name.py
```

### Example Code

```python
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import PromptTemplate
from your_script_name import LLMMessageSystem

# 1. Initialize the Singleton LLM client
chat_api = LLMMessageSystem()

# 2. Run a simple test query
chat_api.chatModel()

# 3. Send structured System + Human messages
messages = [
    SystemMessage(content="You are a great teacher, answer simply."),
    HumanMessage(content="What is LangChain?")
]
chat_api.chatModel_userPrompt(messages)

# 4. Use a PromptTemplate
template = PromptTemplate.from_template("Explain {topic} in one sentence.")
formatted_prompt = template.format(topic="machine learning")
chat_api.chatModel_promptTemplate(formatted_prompt)
```

---

## Project Structure & Methods

| Method | Parameter | Description |
| :--- | :--- | :--- |
| `chatModel()` | `None` | Invokes the model with a hardcoded test prompt (`"what is python? in two words"`). |
| `chatModel_userPrompt(humanmsg)` | `list` | Accepts a list of `SystemMessage` and `HumanMessage` objects to control AI persona and user queries. |
| `chatModel_promptTemplate(prompt)` | `str` / `PromptValue` | Invokes the model using a formatted LangChain prompt template. |
