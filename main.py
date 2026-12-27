import os

LINE = (
    "Simmer chicken backs and ginger, crisp skin, stir its fat into "
    "soy-mirin tare, add thin noodles boiled 90 seconds, jammy egg and "
    "scallions, crumbling skin last with lemon zest to lift the richness."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
        if not os.access(out, os.W_OK):
            raise OSError(out)
    except OSError:
        out = os.path.join(os.getcwd(), "output")
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
