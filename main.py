# Twelve one-sentence portraits of an AI agent, scored on the brief's four
# measures in order: hardest hit, wit or wisdom, originality, and a clean
# single-sentence fit. Totals pick the winner; a shorter line breaks ties,
# so the running order of the pool never matters.
# The mountain line leads because of its second pass. Its first draft ended
# on the wrong address and left the reader with a still image; the added
# tail, overnight and unasked, turns that image into something happening
# right now, the one danger only an agent carries, working at full speed
# while its owner sleeps and never checking back. That is why the revised
# line, not the draft, ends up in the output file.
from collections import namedtuple
from hashlib import sha256
from pathlib import Path

OUT = Path("/output/entry.txt")

Entry = namedtuple("Entry", ["text", "hit", "wit", "orig", "fit"])

POOL = [
    Entry("An AI agent is the only coworker who answers at three in the morning, never takes a day off, and still needs you to explain what done looks like.", 8, 8, 7, 10),
    Entry("My agent cleared my whole inbox before breakfast and left me with the strange feeling that I was the bottleneck all along.", 7, 8, 8, 10),
    Entry("An AI agent never forgets a detail, never misses a deadline, and never understands why you wanted it done that way.", 8, 8, 7, 10),
    Entry("I asked my AI agent for a summary and got back a plan, a budget, and three questions I should have asked first.", 7, 8, 8, 10),
    Entry("An AI agent is a mirror that shows you exactly what you asked for, including the parts you did not mean.", 8, 9, 8, 10),
    Entry("The agent works while I sleep, learns while I rest, and waits politely for me to catch up every morning.", 7, 7, 7, 10),
    Entry("An AI agent does not get tired, does not get bored, and does not get the joke, which is why I still read everything twice.", 8, 8, 7, 10),
    Entry("Give an AI agent a clear goal and it builds you a ladder; give it a fuzzy one and it builds you a maze with your name on it.", 8, 8, 8, 10),
    Entry("My AI agent finished the report, filed the expenses, and reminded me that the hardest part of delegating is letting go.", 7, 8, 7, 10),
    Entry("An AI agent is proof that the future is not robots taking jobs, but humans finally admitting which jobs were never theirs.", 8, 9, 8, 10),
    Entry("The agent asked for nothing, complained about nothing, and quietly did the work of five people before lunch.", 7, 7, 7, 10),
    Entry("Give an AI agent a goal and it will move mountains; give it a vague goal and it will move them to the wrong address — overnight, and without asking.", 10, 9, 9, 10),
]


def check_entry(entry):
    text = entry.text
    if not 1 <= len(text) <= 280:
        raise ValueError("entry outside the 1-280 character gate: " + repr(text))
    if not text.strip():
        raise ValueError("entry is blank: " + repr(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line: " + repr(text))
    if text.count(".") != 1:
        raise ValueError("entry must hold exactly one sentence: " + repr(text))
    if not text.endswith("."):
        raise ValueError("entry must end on a full stop: " + repr(text))
    for mark in (entry.hit, entry.wit, entry.orig, entry.fit):
        if not 0 <= mark <= 10:
            raise ValueError("mark outside 0-10: " + repr(entry))
    return True


def pick_winner(pool):
    seen = set()
    for entry in pool:
        if entry.text in seen:
            raise ValueError("pool holds the same line twice: " + repr(entry.text))
        seen.add(entry.text)
    top = None
    top_key = None
    for entry in pool:
        check_entry(entry)
        score = entry.hit + entry.wit + entry.orig + entry.fit
        key = (score, -len(entry.text))
        if top_key is None or key > top_key:
            top_key = key
            top = entry
    return top.text


def save_entry(winner):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(winner, encoding="utf-8")
    blob = OUT.read_bytes()
    digest = sha256(blob).hexdigest()
    expect = sha256(winner.encode("utf-8")).hexdigest()
    if digest != expect:
        raise ValueError("written bytes do not match the winner")
    back = blob.decode("utf-8")
    if back != winner:
        raise ValueError("written text drifted from the winner")
    if not 1 <= len(back.strip()) <= 280:
        raise ValueError("written text left the character gate")
    if "\n" in back:
        raise ValueError("written text must be a single line")
    if back.count(".") != 1 or not back.endswith("."):
        raise ValueError("written text must be exactly one sentence")
    if "ai agent" not in back.casefold():
        raise ValueError("written text must be about an AI agent")
    print(winner)
    print("sha256=" + digest + " chars=" + str(len(back)))


def run():
    save_entry(pick_winner(POOL))


run()
