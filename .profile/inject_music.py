"""Insert the widget after About me, keeping repeated executions idempotent."""
import re
from pathlib import Path

BASE = "https://raw.githubusercontent.com/clustix/VKMusic-readme/master"
START = "<!-- clustix-music-start -->"
END = "<!-- clustix-music-end -->"
BLOCK = f'''{START}
<picture><source media="(prefers-color-scheme: dark)" srcset="{BASE}/music-card-dark.svg"><img src="{BASE}/music-card-light.svg" width="100%" alt="Now playing or last played track"></picture>
{END}'''

def insert(text):
    text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", text, flags=re.S)
    about = re.search(r'<picture\b[^>]*>(?:(?!</picture>).)*?assets/about-(?:dark|light)\.svg(?:(?!</picture>).)*?</picture>', text, flags=re.S)
    if about:
        i = about.end()
    else:
        i = text.rfind("</div>")
        if i < 0:
            i = len(text)
    # Preserve a single newline boundary regardless of repeated runs.
    return text[:i].rstrip() + "\n\n" + BLOCK + "\n\n" + text[i:].lstrip()

if __name__ == "__main__":
    path = Path("README.md")
    old = path.read_text(encoding="utf-8")
    new = insert(old)
    if new != old:
        path.write_text(new, encoding="utf-8")
