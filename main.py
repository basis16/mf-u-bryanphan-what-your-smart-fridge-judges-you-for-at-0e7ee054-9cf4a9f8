ENTRY = (
    "Family update: fourth opening at 2 AM, and I'm a fridge, not a "
    "streaming service—nothing new dropped since your last barefoot stare."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY)
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
