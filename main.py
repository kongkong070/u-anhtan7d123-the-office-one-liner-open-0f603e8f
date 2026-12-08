import os
import shutil

JOKE = (
    "I put 'focus time' on my calendar, and three coworkers immediately "
    "booked it to ask why I wasn't replying to messages."
)


def clear_children(directory):
    if not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
        return
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be one line")


def main():
    validate(JOKE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    clear_children(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
