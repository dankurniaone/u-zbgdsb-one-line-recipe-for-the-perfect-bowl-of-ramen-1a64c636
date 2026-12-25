"""Write the one-line ramen recipe to entry.txt."""

import os
from pathlib import Path

# One sentence, cookable in order: broth, tare with the skin fat, noodles,
# toppings, then the crisp skin last so it stays crackling in the broth.
LINE = (
    "Simmer chicken backs with ginger for broth, crisp skin dry, stir its "
    "fat into soy-mirin tare, add thin noodles boiled 90 seconds, a jammy "
    "egg and scallions, and crumble skin on last so it crackles."
)


def targets():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        seen.append(Path(env_dir))
    seen.append(Path("/output"))
    seen.append(Path("output"))
    return seen


def main():
    for folder in targets():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
