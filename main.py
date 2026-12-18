"""Grandma's Funniest One-Liner.

Gate: /output/entry.txt, UTF-8, 1-120 characters, one line.
Judge brief (from kit): really a one-line text a grandma would send, the
joke lands, sounds like her voice, works in one read, fresh.

Eight candidates, hand-scored on scene / voice / twist (each /5),
all checked against the 120-character gate:
1. "Your grandpa hid my glasses as a joke. Joke's on him: now I can't
   see how old he got. Love, Grandma" (99 chars)
   scene 4 (glasses-hiding prank), voice 5 (sign-off, sweet-then-savage),
   twist 5 (the prank backfires into an insult she delivers lovingly). 14.
2. "I joined the gym, not to exercise, the instructor is single and you
   are still not married." (91)
   scene 3, voice 5 (matchmaking grandma), twist 3 (known meme shape). 11.
3. "I put your photo on the fridge so I remember to pray for you and not
   eat the cake. Both are working." (102)
   scene 4, voice 4, twist 3 (sweet more than funny). 11.
4. "The church ladies say I text too much. I told them at my age typing
   is my cardio." (84)
   scene 3, voice 4, twist 3. 10.
5. "I told the doctor I'm allergic to my own cooking now, so your
   grandpa makes dinner. He believed me." (102)
   scene 4, voice 4, twist 3. 11.
6. "Your grandpa snores so loud the neighbors filed a noise complaint
   against our bedroom. I framed it." (102)
   scene 4, voice 3, twist 3. 10.
7. "I learned to use emojis. Now I can ignore your grandfather in
   color." (67)
   scene 2, voice 4, twist 3 (short, but generic tech-grandma). 9.
8. "Bingo night got cancelled so I came home early. Your grandpa was
   talking to the cat about me." (96)
   scene 4, voice 3, twist 2 (punchline trails off). 9.

Winner: candidate 1. It reads exactly like a grandma text (family news,
"Love, Grandma" sign-off) and the twist turns her own disadvantage into
the insult, which is the freshest angle of the eight.
"""

import os

LINE = (
    "Your grandpa hid my glasses as a joke. Joke's on him: now I can't "
    "see how old he got. Love, Grandma"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
