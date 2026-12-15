"""Parse a small allowlist of English and Hindi voice commands."""

APP_ALIASES = {
    "chrome": ("chrome", "google chrome", "browser", "क्रोम", "ब्राउज़र", "ब्राउज़र"),
    "edge": ("edge", "microsoft edge", "एज"),
    "vscode": ("vs code", "visual studio code", "वीएस कोड", "विजुअल स्टूडियो कोड"),
    "excel": ("excel", "एक्सेल"),
    "notepad": ("notepad", "नोटपैड"),
    "calculator": ("calculator", "calc", "कैलकुलेटर"),
}
STOP_PHRASES = ("stop assistant", "exit assistant", "quit assistant", "बंद हो जाओ", "असिस्टेंट बंद")


def parse_command(text: str) -> tuple[str, str | None]:
    normalized = " ".join(text.lower().strip().split())
    if any(p in normalized for p in STOP_PHRASES):
        return "stop", None
    prefixes = ("open ", "launch ", "start ", "खोलो ", "खोलें ", "चालू करो ")
    target = normalized
    for prefix in prefixes:
        if normalized.startswith(prefix):
            target = normalized[len(prefix):].strip()
            break
    for key, aliases in APP_ALIASES.items():
        if target in aliases or any(alias in target for alias in aliases):
            return "open", key
    return "unknown", None
