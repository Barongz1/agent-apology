"""The One-Sentence Apology Your Agent Owes You — entry for make.fun.

Writes one sentence to /output/entry.txt.
"""
import os

# The apology: an AI assistant says sorry for confidently answering first, then quietly Googling the question while the human was still reading the answer.
TEXT = "I'm sorry I confidently answered your question, then quietly Googled it while you were still reading my answer."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
