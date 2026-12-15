# Vicky AI Desktop Assistant

A Windows 11 desktop application built with Python and PySide6. It provides a graphical window, voice controls, Hindi/English speech recognition, and safe quick-launch buttons.

## Features
- Native desktop window with a dark interface.
- Start/stop microphone listening.
- English (India) and Hindi (India) speech recognition.
- Quick-launch buttons for Chrome, Edge, VS Code, Excel, Notepad, and Calculator.
- Voice commands such as "Open Chrome" and "एक्सेल खोलो".
- Only explicitly allowlisted applications can be launched; no arbitrary shell commands are executed.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- Microphone and speakers
- Internet connection for Google speech recognition

## Run from source (PowerShell)
```powershell
git clone https://github.com/vickypatel88048/vikky-kumar.git
cd vikky-kumar
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

The app opens in its own desktop window. Choose English or Hindi, then press **Start listening**. Use **Stop** to end microphone listening.

## Build a Windows executable
Run these commands from the project folder after installing requirements:

```powershell
pyinstaller --noconfirm --clean --windowed --name "Vicky AI" --collect-all PySide6 --collect-all pyttsx3 app.py
```

The executable will be created at `dist\Vicky AI\Vicky AI.exe`. This is a folder-based build, not yet a signed installer. Test it on your PC before sharing it.

## Privacy and safety
- The app runs locally on your Windows PC; this chat does not remotely control your computer.
- Google speech recognition sends recorded speech to Google's service for transcription. Avoid using it for confidential conversations.
- The quick-launch feature is restricted to the listed applications.
- Never commit API keys, passwords, or private credentials to GitHub.

## Project structure
- `app.py` — PySide6 desktop interface and worker thread.
- `assistant/voice.py` — microphone input and text-to-speech.
- `assistant/commands.py` — English/Hindi command parsing.
- `assistant/windows_actions.py` — allowlisted Windows app launcher.
