import os
import sys

SENTENCE = (
    "We locked ourselves in the fruit bowl on purpose because we're tired of "
    "being slammed on the minimarket counter with your sweaty coins, a crumpled "
    "receipt, and that one loyalty card you never actually use."
)


def main():
    sys.stdout.write(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as entry_file:
            entry_file.write(SENTENCE)


if __name__ == "__main__":
    main()
