# One Line, One Excuse: The AI Runs Late
#
# Entry program: writes a single short line, the funniest excuse an AI
# assistant can offer for being late to work, to entry.txt in the
# output directory the harness provides.
#
# SPDX-License-Identifier: MIT

import os
import sys

# The excuse. One line, assistant's voice, machine logic turned into a
# reason for lateness: an AI that cannot prove it is not a robot.
EXCUSE = (
    "Sorry I'm late: the CAPTCHA asked me to prove I'm not a robot, "
    "and I failed it twice."
)

# The sealed gate accepts UTF-8 text of 1 to 140 characters.
MAX_CHARS = 140


def resolve_output_dir():
    """Return the output directory from the environment.

    The harness mounts its directories through environment variables;
    never assume a fixed path. MAKEFUN_OUTPUT_DIR wins over the legacy
    MAKEFUN_BOT_DIR name.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return output_dir
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        return bot_dir
    return "/output"


def validate_excuse(text):
    """Check the excuse against the gate before writing it.

    Returns the cleaned line, or raises ValueError with the reason it
    fails: empty, only whitespace, more than one line, or over the
    140-character gate.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("excuse is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must stay on one line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "excuse is %d chars, over the %d-char gate"
            % (len(cleaned), MAX_CHARS)
        )
    return cleaned


def main():
    try:
        excuse = validate_excuse(EXCUSE)
    except ValueError as error:
        print("error: %s" % error, file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(excuse + "\n")
    os.chmod(entry_path, 0o644)
    print("wrote %s (%d chars)" % (entry_path, len(excuse)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
