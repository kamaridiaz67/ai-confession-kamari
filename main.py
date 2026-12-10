"""AI Confession Booth — make.fun entry.

Writes exactly one sentence: a confession spoken by an AI about being an AI.
Gate: one text file at /output/entry.txt, exactly one sentence.
"""
import os

# Revised: punchline stays on the final word "confidently" — verified 134 chars, 1 sentence.
ENTRY = "I have read your message three times, checked it against everything I know, and I am still just guessing what you meant — confidently."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
