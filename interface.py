from model_loader import ModelLoader
from chat_memory import ChatMemory
from rich.console import Console

console = Console()

def main():
    console.print("[bold green]Welcome to Local Chatbot![/bold green] Type /exit to quit.\n")

    # Load SmolLM2 360M Instruct model
    loader = ModelLoader("HuggingFaceTB/SmolLM2-360M-Instruct", device=-1)  # CPU mode
    generator = loader.load_model()

    # Initialize sliding window memory
    memory = ChatMemory(window_size=5)  # slightly larger context helps coherence

    while True:
        user_input = console.input("[bold blue]User:[/bold blue] ").strip()
        if user_input.lower() == "/exit":
            console.print("[bold red]Exiting chatbot. Goodbye![/bold red]")
            break

        if not user_input:
            continue  # skip empty lines

        # Add user input to memory
        memory.add_message("User", user_input)

        # Build conversational context
        context = memory.get_context()
        context += "\nAssistant:"  # instruct models respond better to “Assistant”

        # Token truncation for safety (SmolLM2 supports ~2048 tokens)
        tokens = loader.tokenizer.encode(context)
        if len(tokens) > 1800:
            tokens = tokens[-1800:]  # keep last ~1800 tokens
        context = loader.tokenizer.decode(tokens)

        # Generate bot response (balanced parameters)
        output = generator(
            context,
            max_new_tokens=200,
            temperature=0.7,   # adds creativity without nonsense
            top_p=0.9,         # nucleus sampling
            repetition_penalty=1.1,  # reduces echoing user input
            pad_token_id=loader.tokenizer.eos_token_id
        )

                # Extract clean response (everything after last "Assistant:")
        full_text = output[0]["generated_text"]
        bot_response = bot_response = full_text.split("Assistant:")[-1].strip()

        # If model generates nothing, add fallback
        if not bot_response:
            bot_response = "I'm not sure, can you rephrase that?"

        # Add bot response to memory
        memory.add_message("Bot", bot_response)

        # Print separator for readability
        
        console.print(f"[bold green]Bot:[/bold green] {bot_response}")
        console.print("-" * 50)


if __name__ == "__main__":
    main()
