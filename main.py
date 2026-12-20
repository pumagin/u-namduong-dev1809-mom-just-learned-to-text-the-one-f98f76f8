import os

# Mom's first text: all caps, a secret for one kid, sent to everyone.
# The turn is her realizing mid-message where it landed, then greeting
# the whole family as if nothing happened.
LINE = (
    "DONT TELL DAD I HID HIS HEARING AIDS SO HE STOPS YELLING AT THE NEWS. "
    "WAIT. IS THIS EVERYONE? HI EVERYONE!! ITS MOM"
)


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("out", exist_ok=True)
        with open(os.path.join("out", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
