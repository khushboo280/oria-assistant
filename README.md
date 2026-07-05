# ✦ Oria - AI Voice Assistant

Ever wanted your own Jarvis? That's exactly what I was thinking when I built Oria.

Oria is a voice-controlled AI assistant that actually listens to you, thinks, and talks back — no typing needed. Built completely from scratch in Python as a learning project to understand how real AI products work under the hood.

## 🚀 What Oria Can Do
- 🎤 Listens to your voice and converts it to text
- 🧠 Thinks using Groq's LLaMA 3.1 AI model
- 🔊 Talks back with a natural voice
- 💾 Remembers your conversation context
- 🌐 Opens websites like YouTube, GitHub, LinkedIn
- 💻 Opens apps like Notepad, Calculator
- 🔍 Searches Google on your command
- 🕐 Tells you time and date
- 🔋 Checks battery and system info
- 🖥️ Clean desktop GUI with status indicators

## 🛠️ Tech Stack
- **Python** — core language
- **Groq API + LLaMA 3.1** — AI brain (free tier)
- **SpeechRecognition** — ears
- **pyttsx3** — voice
- **customtkinter** — modern GUI

## ⚙️ Run It Yourself

```bash
# Clone the repo
git clone https://github.com/khushboo280/oria-assistant.git
cd oria-assistant

# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Add your Groq API key
# Create a .env file and add:
# GROQ_API_KEY=your_key_here

# Run
python main.py
```

## 💡 What I Learned
- How APIs work in real applications
- Threading — keeping UI responsive while AI thinks
- Speech recognition and synthesis pipelines
- Building clean project architecture with separation of concerns
- Git, virtual environments, and professional Python practices

## 👩‍💻 About
Built by Khushboo as a hands-on learning project.
Not just another tutorial copy — every line written and debugged personally.