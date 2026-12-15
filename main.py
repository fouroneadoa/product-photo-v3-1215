#!/usr/bin/env python3
"""Product Photo Prompt Formula entry.

Writes one audit-strip formula (8 locked + 1 swap + 4 trap fixes = 13
decisions, 0 guessed) plus a label-true amber serum example that mirrors
every locked number, to entry.txt in the grader output directory.
Standard library only.
"""

ENTRY = (
    "AUDIT: 8 locked (frame/angle/lens/light/backdrop/shadow/label/style)"
    " + 1 swap + 4 trap fixes = 13, 0 guessed.\n"
    "FORMULA: Studio photo of [SWAP: product+material+size], hero fills"
    " 84% of 1:1 frame, camera 36° above front-left, 90mm f/8 tack-sharp,"
    " softbox 45° left, 5500K, fill right at 35%, seamless #F4F1EA,"
    " contact shadow 16% right, label square-on, true colour, undistorted;"
    " no hands/props/reflections.\n"
    "TRAPS: glossy: feather key 15° off label. dark: backdrop #E8E2D4,"
    " +0.7 stop. clear: black edge cards, 22% backlight. white: backdrop"
    " #E9E4D8, shadow 24%.\n"
    "EXAMPLE: Amber glass serum bottle, 30ml, label square-on, fills 84%"
    " of 1:1 frame, 36° above front-left, 90mm f/8, softbox 45° left"
    " 5500K, fill 35%, #F4F1EA seamless, 16% shadow right, true colour,"
    " no hands/props."
)


def validate_length(text):
    """Competition caps: 1-780 characters and under 120 words."""
    chars = len(text)
    words = len(text.split())
    assert 1 <= chars <= 780, f"char count {chars} outside 1-780"
    assert words < 120, f"word count {words} not under 120"
    assert text.strip(), "entry must not be only whitespace"
    return chars, words


MIRROR_TOKENS = (
    "84%",
    "36°",
    "90mm",
    "f/8",
    "45°",
    "5500K",
    "35%",
    "#F4F1EA",
    "16%",
    "label square-on",
)


def validate_audit_and_mirror(text):
    """Audit arithmetic 8+1+4=13 and every locked token mirrored twice:
    once in the formula, once in the filled example."""
    assert 8 + 1 + 4 == 13, "audit arithmetic must total 13"
    assert "8 locked" in text, "audit must name 8 locked decisions"
    assert "+ 1 swap + 4 trap fixes = 13, 0 guessed." in text, (
        "audit strip must read 8 + 1 + 4 = 13, 0 guessed"
    )
    locked = "frame/angle/lens/light/backdrop/shadow/label/style"
    assert locked in text, "audit must list all 8 locked slots"
    assert len(locked.split("/")) == 8, "locked slot list must hold 8 slots"
    for trap in ("glossy:", "dark:", "clear:", "white:"):
        assert text.count(trap) == 1, f"trap fix {trap} must appear once"
    for token in MIRROR_TOKENS:
        count = text.count(token)
        assert count == 2, f"mirror token {token!r} appears {count} times, want 2"
    return 13, len(MIRROR_TOKENS)


def resolve_output_dir():
    """MAKEFUN_OUTPUT_DIR first, then OUT_DIR, then /output.

    Never deletes the output directory: it is the grader mount point.
    """
    import os

    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    import os

    chars, words = validate_length(ENTRY)
    total, mirrors = validate_audit_and_mirror(ENTRY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(
        f"wrote {path}: {chars} chars, {words} words, "
        f"audit total {total}, {mirrors} mirror tokens x2"
    )


if __name__ == "__main__":
    main()
