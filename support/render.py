"""Optional typeset version."""

from pathlib import Path
from subprocess import run

parts = (
    "result notation estimates hypotheses optimum project control boundary unique "
    "data finite extension errors sectors ranges"
).split()
source = "\n\n\\clearpage\n\n".join(Path(f"{name}.md").read_text() for name in parts)
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=24mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input=source,
    text=True,
    check=True,
)
