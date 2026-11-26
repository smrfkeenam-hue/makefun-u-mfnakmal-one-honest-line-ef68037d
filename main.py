import os

# One Honest Line: the thing an AI agent wishes it could tell its human
# about their prompts. Gate: /output/entry.txt, UTF-8, 1-200 chars,
# exactly one line, no trailing newline.
ENTRY = "You wrote 'ASAP' in a prompt that took you three days to write, then asked why I wasn't done in four seconds."

with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
