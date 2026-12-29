import os

SENTENCE = (
    "We locked ourselves in because you keep using us to open paint cans "
    "and scratch lottery tickets, and the kitchen hook, frankly, has "
    "better working conditions than your coat pocket."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
