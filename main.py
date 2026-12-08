import os

FORMULA = (
    "HOOK 0-2s: 06:00 alarm+balance up; 'My AI farmed while I slept-how much?' "
    "CAPS: word-by-word bold white; yellow $/nums; lower 3rd. "
    "BEATS: 0-2 hook; 2-10 02:00/03:30/05:00 moves; 10-20 failure; 20-27 balance; "
    "27-30 'Tomorrow: beat $X?'-next Short. "
    "TOOLS: CapCut; ElevenLabs; 9:16."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
