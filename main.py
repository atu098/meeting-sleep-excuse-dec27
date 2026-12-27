#!/usr/bin/env python3
# Draft notes (meeting-sleep-excuse-dec27):
# Task: one clean excuse, blurted on waking in a work meeting, <=160 chars.
# Judge rewards: on-topic first, then a sharp twist, then believability,
# freshness over office cliches, and a short clean punchline.
# Rejected: "just resting my eyes" -- heard a thousand times, no twist.
# Rejected: "visualising the roadmap, nap as a milestone" -- clever jargon
#   but nobody blurts "milestone" while wiping drool off their chin.
# Rejected: "agreeing so hard my nodding became a lullaby" -- good physical
#   image, but the nodding-to-sleep path needs a beat too long to land.
# Rejected: "brain on mute, camera off, consciousness off" -- reads like a
#   list written at a desk, not a panic excuse said out loud.
# Kept: the "quick sync" that ran forty minutes. Everyone has sat through
#   one, so the setup is instant and needs no explanation.
# Twist: blame the meeting's own lie about its length, not tiredness.
# "Low-power mode" reframes sleep as a device setting, which sounds like
#   the kind of nonsense a caught worker invents on the spot.
# "My battery believed you" gives the absurd detail and the final sting:
#   even the body trusted the agenda more than it should have.
# Keep it two short, clean beats so the second sentence is the punchline.
import os

LINE = (
    "Sorry, I wasn't asleep \u2014 I was in low-power mode. You said "
    "'quick sync' forty minutes ago, and my battery believed you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
