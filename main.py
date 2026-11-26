# u-kreutzx-one-line-robot-wedding-vows-a154ba4b: one funny line of robot
# wedding vows, at most 160 characters. The program writes that single line
# to /output/entry.txt.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Gate: the entry is one line of 1-160 characters.
MAX_CHARS = 160

# The joke in three beats: the setup borrows the classic wedding-vow cadence
# ("in sickness and in health"), the middle swaps in machine states (Wi-Fi,
# airplane mode), and the kicker rewrites "till death do us part" as "till a
# factory reset do us part" — a vow that ends in a wipe. No recycled template,
# one absurdly specific machine detail, the laugh lands in the last words.
MESSAGE = "I promise to love you in sickness and in health, in Wi-Fi and in airplane mode, till a factory reset do us part."


def validate_message(text):
    assert 1 <= len(text) <= MAX_CHARS, f"message is {len(text)} chars, must be 1-160"
    assert text.strip(), "message must not be only whitespace"
    assert "\n" not in text, "message must be a single line"


def main():
    validate_message(MESSAGE)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
