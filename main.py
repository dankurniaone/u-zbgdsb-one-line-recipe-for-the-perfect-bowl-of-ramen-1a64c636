import os

TEXT = (
    "Simmer chicken backs and ginger for broth, crisp skin, "
    "stir its fat into soy-mirin tare, add thin noodles boiled "
    "90 seconds, jammy egg and scallions, crumbling skin last "
    "so every bite starts crisp."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
