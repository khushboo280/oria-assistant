import customtkinter as ctk
import threading
from src.speech import speak, listen
from src.ai_engine import get_ai_response
from src.memory import ConversationMemory
from src.skills.router import route_command
from config import ASSISTANT_NAME

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class OriaGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.is_speaking = False   #for stopping
        self.title("Oria - AI Assistant")
        self.geometry("500x700")
        self.minsize(400, 600)
        self.memory = ConversationMemory()
        self.is_listening = False
        self._build_header()
        self._build_conversation()
        self._build_buttons()

    def _build_header(self):
        header = ctk.CTkFrame(self, height=100, corner_radius=0)
        header.pack(fill="x")
        ctk.CTkLabel(
            header,
            text="✦ ORIA",
            font=ctk.CTkFont(size=32, weight="bold")
        ).pack(pady=(20, 5))
        self.status_label = ctk.CTkLabel(
            header,
            text="● Online",
            font=ctk.CTkFont(size=12),
            text_color="green"
        )
        self.status_label.pack()

    def _build_conversation(self):
        self.conversation_box = ctk.CTkTextbox(
            self,
            font=ctk.CTkFont(size=13),
            wrap="word",
            state="disabled",
            corner_radius=10
        )
        self.conversation_box.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

    def _build_buttons(self):
        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.pack(fill="x", padx=20, pady=15)
        self.mic_button = ctk.CTkButton(
            button_frame,
            text="🎤 Speak",
            font=ctk.CTkFont(size=15, weight="bold"),
            height=50,
            corner_radius=25,
            command=self._on_speak_clicked
        )
        self.mic_button.pack(side="left", fill="x", expand=True, padx=(0,10))
        ctk.CTkButton(
            button_frame,
            text="🗑 New Chat",
            height=50,
            width=100,
            corner_radius=25,
            fg_color="gray30",
            hover_color="gray20",
            command=self._on_clear_clicked
        ).pack(side="right")

        self.stop_button = ctk.CTkButton(  
            button_frame,
            text="⏹ Stop",
            height=50,
            width=100,
            corner_radius=25,
            fg_color="red",
            hover_color="darkred",
            command=self._on_stop_clicked
         )
        self.stop_button.pack(side="right", padx=(10,0)) 

    def _on_stop_clicked(self):   
         self.is_speaking = False
         self.after(0, lambda: self.status_label.configure(
              text="● Online", text_color="green"))
         self.after(0, lambda: self.mic_button.configure(text="🎤 Speak"))
         self.is_listening = False   

    def _add_message(self, role, text):
        self.conversation_box.configure(state="normal")
        if role == "user":
            self.conversation_box.insert("end", f"You: {text}\n\n")
        else:
            self.conversation_box.insert("end", f"Oria: {text}\n\n")
        self.conversation_box.see("end")
        self.conversation_box.configure(state="disabled")

    def _on_clear_clicked(self):
        self.memory.clear()
        self.conversation_box.configure(state="normal")
        self.conversation_box.delete("1.0", "end")
        self.conversation_box.configure(state="disabled")
        self._add_message("assistant", "New chat started. How can I help you?")

    def _on_speak_clicked(self):
        if self.is_listening:
            return
        threading.Thread(target=self._listen_and_respond, daemon=True).start()

    def _listen_and_respond(self):
        self.is_listening = True
        self.after(0, lambda: self.status_label.configure(
            text="● Listening...", text_color="red"))
        self.after(0, lambda: self.mic_button.configure(
            text="🔴 Listening..."))
        user_input = listen()
        if not user_input:
            self.after(0, lambda: self.status_label.configure(
                text="● Online", text_color="green"))
            self.after(0, lambda: self.mic_button.configure(text="🎤 Speak"))
            self.is_listening = False
            return
        self.after(0, lambda: self._add_message("user", user_input))
        if any(word in user_input for word in ["goodbye", "bye", "exit"]):
            speak("Goodbye! Have a wonderful day!")
            self.after(0, lambda: self._add_message("assistant", "Goodbye! Have a wonderful day!"))
            self.after(2000, self.quit)
            return
        self.after(0, lambda: self.status_label.configure(
            text="● Thinking...", text_color="orange"))
        skill_response = route_command(user_input)
        if skill_response:
            response = skill_response
        else:
            self.memory.add_user_message(user_input)
            response = get_ai_response(self.memory.get_history())
            self.memory.add_assistant_message(response)
        self.after(0, lambda: self._add_message("assistant", response))
        self.after(0, lambda: self.status_label.configure(
            text="● Online", text_color="green"))
        self.after(0, lambda: self.mic_button.configure(text="🎤 Speak"))
        self.is_listening = False
        threading.Thread(target=speak, args=(response,), daemon=True).start()