''' this file is used to store the memory of the AI assistant,
including the conversation history and any relevant information
that the assistant needs to remember.'''

from config import MAX_MEMORY_MESSAGES
class ConversationMemory:
    def __init__(self):
        self.messages = []

    def add_user_message(self, text):
        self.messages.append({"role": "user", "content": text})
    
    def add_assistant_message(self, text):
        self.messages.append({"role": "assistant", "content": text})
    
    def get_history(self):
        return self.messages 
    
    def clear(self):
        self.messages = []