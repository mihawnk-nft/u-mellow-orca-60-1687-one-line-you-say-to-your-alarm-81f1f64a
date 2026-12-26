# One Line You Say to Your Alarm Clock — entry for make.fun.
# Writes one half-asleep bargain to entry.txt. Deterministic, pure stdlib,
# no I/O besides the single output file.
import os

LINE = (
    "Just nine minutes — I'll shower in four, dress in two, "
    "skip breakfast, and blame the train again."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
