import os

RULE = (
    "Please cover your dish, lovely colleague: uncovered, marinara maps a "
    "constellation and the next lunch navigates by the ceiling tomorrow."
)


def main():
    # Challenger class: marinara constellation on the ceiling, 136 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
