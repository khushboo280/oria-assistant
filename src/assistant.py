# ensure proper coordination between the AI engine and the assistant's memory
from  src.speech import speak, listen
from src.ai_engine import get_ai_response
from src.memory import ConversationMemory
from config import ASSISTANT_NAME
from src.skills.router import route_command

class Oria:
    def __init__(self):
        self.memory = ConversationMemory()

    def process_command(self, user_input):
        # add user input to memory
        self.memory.add_user_message(user_input)

        # get AI response
        ai_response = get_ai_response(self.memory.get_history())

        # add AI response to memory
        self.memory.add_assistant_message(ai_response)

        return ai_response

    def run(self):
        speak(f"Hello I am {ASSISTANT_NAME}")
        while True:
            input("Press Enter to speak...")
            user_input = listen()
            
            if not user_input:
               continue
            if "goodbye" in user_input or "bye" in user_input:
                speak("Goodbye! Have a wonderful day!")
                break
            skill_response = route_command(user_input)
            if skill_response:
                 speak(skill_response)
            else:
                 response = self.process_command(user_input)
                 speak(response)