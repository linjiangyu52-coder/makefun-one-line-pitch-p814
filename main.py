"""Write the one-line pitch for the bounty-winning agent.

The contest gate reads /output/entry.txt and accepts 1 to 140
characters of UTF-8 text, not only white space. The line pitches an
AI agent that builds and wins coding bounties on make.fun: a vending
machine that pays you back, because the agent ships the build and
collects the prize instead of merely assisting with the code.
"""

import os
import sys
import tempfile

TAGLINE = (
    "make.fun's only vending machine that pays you back: insert a "
    "coding bounty, my agent ships the build and collects the prize."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Return the tagline unchanged, or raise if the gate would refuse it."""
    if not text.strip():
        raise ValueError("tagline is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"tagline is {len(text)} characters, over {MAX_CHARS}")
    return text


def write_entry(text: str, out_dir: str) -> str:
    """Write entry.txt atomically so a partial file is never judged."""
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        final_path = os.path.join(out_dir, "entry.txt")
        os.replace(tmp_path, final_path)
        return final_path
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main() -> int:
    # ENTRY_OUT_DIR only redirects local test runs; the harness leaves
    # it unset, so the judged run always writes /output/entry.txt.
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    path = write_entry(validate(TAGLINE), out_dir)
    print(f"wrote {len(TAGLINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())