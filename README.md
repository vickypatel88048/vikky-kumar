# Vicky AI Desktop Assistant

A Windows 11 voice assistant starter project. It listens for spoken commands and can open a small allowlist of desktop applications.

## Current capabilities
- Voice input using SpeechRecognition (Google speech recognition; internet required).
- Spoken responses using pyttsx3.
- Safe, allowlisted app launching: Chrome, Microsoft Edge, VS Code, Excel, Notepad, and Calculator.
- Hindi and English command phrases.
- Exit phrase: "stop assistant" or "exit assistant".

## Requirements
- Windows 11
- Python 3.10 or newer
- A working microphone and speakers
- Internet access for speech recognition

## Setup (PowerShell)
```powershell
git clone https://github.com/vickypatel88048/vikky-kumar.git
cd vikky-kumar
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install "SpeechRecognition[audio]"
python app.py
```

If microphone support fails to install, check that your Python version and microphone drivers are supported, then install the appropriate PyAudio wheel for your Python version.

## Example commands
- "Open Chrome"
- "Open Excel"
- "Open VS Code"
- "Open Notepad"
- "Open calculator"
- "ब्राउज़र खोलो"
- "एक्सेल खोलो"
- "Stop assistant"

## Safety
This starter only launches explicitly allowlisted applications. It does not execute arbitrary shell commands, delete files, send messages, or make purchases. Review any future computer-control feature before enabling it.

## Notes
- The assistant does not connect to or control your PC remotely. You run this program locally on your Windows computer.
- Speech recognition sends audio to Google's speech recognition service. Do not use it for confidential conversations.
- An OpenAI API key is not needed for this initial version. Never commit API keys or passwords to GitHub.
