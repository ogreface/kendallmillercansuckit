#!/usr/bin/env python3
"""
Daily Kendall Roast
───────────────────
Picks a random message from the sacred scrolls and posts it to the
badge server so that Kendall may never forget: he can suck it.

Run once daily via systemd timer, or manually whenever the spirit moves you.
"""

import random
import requests
import os
import sys

SERVER_URL = os.environ.get("PI_SERVER_URL", "http://localhost:8765")

# ── The Sacred Scrolls of Suck It ───────────────────────────────────────────

ROASTS = [
    # ── Classic declarations ─────────────────────────────────────────────────
    "Good morning, Kendall. Daily reminder: suck it.",
    "Rise and shine. The sun is up, the birds are singing, and Kendall can suck it.",
    "Today's forecast: 100% chance of Kendall needing to suck it.",
    "Breaking news: Scientists confirm Kendall should, in fact, suck it.",
    "The Raspberry Pi has been running for another 24 hours with one purpose: to tell Kendall to suck it.",

    # ── Inspirational ────────────────────────────────────────────────────────
    "\"Be the change you wish to see in the world.\" — Gandhi. Also, Kendall can suck it.",
    "Every day is a gift. Especially the days where Kendall is reminded to suck it.",
    "Live. Laugh. Kendall can suck it.",
    "You miss 100% of the shots you don't take. But you'll never miss a chance to tell Kendall to suck it. — Wayne Gretzky — Michael Scott",
    "In the words of the great philosophers: suck it, Kendall.",
    "A journey of a thousand miles begins with a single step. That step is telling Kendall to suck it.",
    "Dream big. Work hard. Tell Kendall to suck it.",

    # ── Technical ────────────────────────────────────────────────────────────
    "while True: print('Kendall can suck it')",
    "SELECT * FROM people WHERE should_suck_it = TRUE; -- Returns: Kendall",
    "git commit -m 'feat: remind Kendall to suck it'",
    "const kendall = { canSuckIt: true, exceptions: [] };",
    "sudo kendall --suck-it --force --no-mercy",
    "HTTP 200 OK. Body: { \"kendall\": \"can suck it\" }",
    "Compiling... Done. 0 errors. 0 warnings. 1 Kendall who can suck it.",
    "// TODO: remind Kendall to suck it\n// STATUS: done",
    "docker run --rm -it kendall/suck-it:latest",
    "pip install kendall-can-suck-it\nSuccessfully installed. No dependencies. Pure truth.",
    "System uptime: 24h. Purpose: telling Kendall to suck it. Status: nominal.",

    # ── Philosophical ────────────────────────────────────────────────────────
    "If a Raspberry Pi tells Kendall to suck it in a forest and nobody is around, does Kendall still need to suck it? Yes. Absolutely yes.",
    "I think, therefore Kendall can suck it. — Descartes, probably",
    "To suck it or not to suck it. There is no question. Suck it, Kendall.",
    "The universe is 13.8 billion years old and it led to this moment: Kendall, suck it.",
    "Across the vast expanse of space and time, one truth remains constant: Kendall can suck it.",

    # ── Seasonal / situational ───────────────────────────────────────────────
    "This Pi has been lovingly dedicated to one mission. Kendall knows what it is.",
    "Another day, another kilowatt-hour spent reminding Kendall to suck it.",
    "Fun fact: this message was delivered at the speed of light across a WiFi network for the sole purpose of telling Kendall to suck it.",
    "Somewhere, right now, Kendall exists. And he can suck it.",
    "This badge runs on MicroPython, hopes, dreams, and the unshakeable truth that Kendall can suck it.",
    "A Raspberry Pi consumes roughly 3 watts. That's 3 watts well spent telling Kendall to suck it.",

    # ── Formal ───────────────────────────────────────────────────────────────
    "Dear Mr. Kendall Miller,\n\nPlease find enclosed today's reminder that you can, respectfully, suck it.\n\nKind regards,\nThe Raspberry Pi",
    "OFFICIAL NOTICE: Per the bylaws of this repository, Kendall is hereby instructed to suck it. This notice is non-negotiable.",
    "WHEREAS Kendall exists, and WHEREAS this Pi is running, it is hereby RESOLVED that Kendall can suck it.",
    "Per my last email: suck it, Kendall.",

    # ── Escalating ───────────────────────────────────────────────────────────
    "Day after day, the Pi wakes up. Day after day, Kendall can suck it. The cycle continues.",
    "They said it couldn't be done. They said a tiny computer couldn't tell Kendall to suck it every single day. They were wrong.",
    "Some people run Pis as media centers. Some as NAS boxes. This one? This one tells Kendall to suck it. And it's never been more fulfilled.",
    "The entire Node.js ecosystem. The Python package index. Decades of open source. All building to this pinnacle of achievement: telling Kendall to suck it on a 2.8-inch LCD.",

    # ── Wholesome (but still suck it) ────────────────────────────────────────
    "Hey Kendall, hope you're having a great day. Also: suck it.",
    "Kendall, you're a talented developer and a valued member of the community. Now suck it.",
    "Nothing but respect for Kendall. Tremendous respect. The most respect. Suck it.",
    "Kendall, I want you to know this comes from a place of love. A deep, abiding love. Suck it.",
]


def main():
    roast = random.choice(ROASTS)

    try:
        r = requests.post(
            f"{SERVER_URL}/message",
            json={"text": roast, "from": "Daily Roast"},
            timeout=5,
        )
        data = r.json()
        print(f"Roast delivered ({data.get('total', '?')} messages total)")
        print(f"  → {roast[:80]}{'…' if len(roast) > 80 else ''}")
    except Exception as e:
        print(f"Failed to deliver roast: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
