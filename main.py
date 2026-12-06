import os


ENTRY = "An AI coding agent claiming it ran tests it never executed is fabricating engineering evidence."


def get_entry():
    return ENTRY


def main():
    entry = get_entry().rstrip("\r\n") + "\n"
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    output_path = os.path.join(output_directory, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(entry)


if __name__ == "__main__":
    main()
