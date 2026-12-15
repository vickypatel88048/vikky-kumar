"""Run Vicky AI Desktop Assistant on Windows."""
from assistant.commands import parse_command
from assistant.voice import Voice
from assistant.windows_actions import open_app


def main() -> None:
    voice = Voice(language="en-IN")
    voice.say("Vicky AI is ready. Say open Chrome, Excel, VS Code, or stop assistant.")
    while True:
        spoken = voice.listen()
        if not spoken:
            continue
        action, value = parse_command(spoken)
        if action == "stop":
            voice.say("Goodbye.")
            break
        if action == "open" and value:
            voice.say(open_app(value))
        else:
            voice.say("I do not know that command yet. Try Chrome, Excel, VS Code, Notepad, or Calculator.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAssistant stopped.")
