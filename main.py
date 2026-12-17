ENTRY = (
    "3-min prep, scale it: 100g coarse coffee + 800g cold water in jar, "
    "steep 16h, filter; serve 1:1 over ice. "
    "Secret: pinch salt, never squeeze grounds—no bitterness."
)


def emit() -> None:
    print(ENTRY)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    assert len(ENTRY) == 162
    emit()
