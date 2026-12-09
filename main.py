from pathlib import Path

ENTRY = "Grandma set the Wi-Fi password to our cat's name, then started renaming the cat whenever we guessed it."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY, encoding="utf-8")
