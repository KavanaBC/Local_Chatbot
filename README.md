# Local Chatbot — SmolLM2 Instruct

---

## Overview

This project implements a lightweight local chatbot powered by Hugging Face’s SmolLM2-360M-Instruct model.
It demonstrates how to load a local or cloud-based LLM, maintain conversational context using a sliding memory window, and interact via a clean terminal interface with formatted console output.

The chatbot:

    - entirely locally (CPU or GPU)
    - Maintains short-term conversational context
    - Uses SmolLM2-360M-Instruct, a small instruction-tuned LLM
    - Produces context-aware, coherent responses

---

## Core Components

- **interface.py** Main entry point. Handles chat loop, model inference, and console I/O
- **chat_memory.py** Maintains a sliding window of recent conversation turns
- **model_loader.py** Loads the Hugging Face model and tokenizer using the Transformers library
- **requirements.txt** Lists dependencies needed to run the chatbot

---

## 🗂️ Setup Instructions

- **Clone the Repository** 
  ```bash 
   git clone <repository_url>
   cd \<repository_folder\> 
   ```

- **Create a Virtual Environment and Activate it**
  ```bash 
   python -m venv venv
   venv\Scripts\activate
   ```

- **install Dependencies**
  ```bash 
  pip install -r requirements.txt
  ```

- **Running the Chatbot**
  ```bash 
  python interface.py
  ```

- **You’ll see a greeting message like**
  ```bash 
  Welcome to Local Chatbot! Type /exit to quit
  ```

- **Then you can chat interactively**
  ```bash
   User: Hi there!
   Bot: Hello! How can I help you today?
   ```

- **To exit the chatbot, type**
  ```bash
  /exit
  ``` 
---  

## How It Works

### Model Loading (model_loader.py)

-Loads a Hugging Face Transformers text generation model (SmolLM2-360M-Instruct)
-Uses CPU by default (device=-1), GPU if available (device=0)

### Memory Management (chat_memory.py)

-Stores recent messages in a sliding window (default 5)
-Keeps conversation context short to avoid token overflow

### Chat Interface (interface.py)

-Accepts user input from the console
-Builds a conversational prompt including past exchanges
-Generates a response with balanced creativity parameters:
    -temperature = 0.8
    -top_p = 0.9
    -repetition_penalty = 1.15
-Displays formatted conversation using Rich console colors

### Explanation vid

[Click here](https://drive.google.com/drive/u/2/folders/1NJzZwwAouPMbeR9lu7womXpUomPYsDzY)

---

## License

This project is for educational and research use only — designed to demonstrate local LLM integration and memory-based conversation handling.

---

## By Kavana B C 
