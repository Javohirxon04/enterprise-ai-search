class ConversationMemory:
    """
    Simple in-memory conversation storage.
    """

    def __init__(self):
        self.memory = {}

    def add_message(self, conversation_id: str, role: str, content: str):
        if conversation_id not in self.memory:
            self.memory[conversation_id] = []

        self.memory[conversation_id].append(
            {
                "role": role,
                "content": content,
            }
        )

    def get_history(self, conversation_id: str):
        return self.memory.get(conversation_id, [])

    def clear(self, conversation_id: str):
        if conversation_id in self.memory:
            del self.memory[conversation_id]

    def clear(self, conversation_id: str):
        if conversation_id in self.memory:
            del self.memory[conversation_id]
