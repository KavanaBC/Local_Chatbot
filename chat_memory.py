class ChatMemory:
    """
    Maintains conversation history with sliding window logic.
    """
    def __init__(self, window_size=3):
        self.window_size = window_size
        self.memory = []

    def add_message(self, role, text):
        self.memory.append(f"{role}: {text}")
    # Keep only last N messages, not turns × 2
        if len(self.memory) > self.window_size:
            self.memory = self.memory[-self.window_size:]


    def get_context(self):
        """Return current memory as a single string for context."""
        return "\n".join(self.memory)
