# One line about an AI agent, judged hardest first.
# The brief asks for exactly one sentence about an AI agent, any tone,
# and the line that hits hardest wins a blind pairwise judge.
# Twelve contenders were written out by hand, each given four marks in
# the brief's own order, then ranked. That order is hit first, then wit
# or wisdom, then originality, then a clean single-sentence fit.
# Totals decide the pick, and a shorter line wins any tie, so the result
# never depends on ordering.
# The front-runner went through one more edit: the draft stopped at the
# wrong address, a static paradox. The revision below adds the overnight
# sting, "overnight, and without asking", which turns the paradox into
# an active threat and is the one thing only an agent does: it acts
# while you sleep and never checks back. That edit lifts its hit from
# 9 to 10 and is why the revised line, not the draft, takes the prize.
# Nothing else in the set catches it, since every rival either states
# a familiar truth or spends its one sentence setting up its turn.
import hashlib
import pathlib
TARGET = pathlib.Path("/output/entry.txt")
CONTENDERS = [
    {"line": "An AI agent is the only employee who never sleeps, never quits, and still asks you what 'done' means.", "marks": (8, 8, 7, 10)},
    {"line": "My AI agent read my entire inbox, did everything I asked, and somehow still made me feel like the lazy one.", "marks": (7, 8, 7, 10)},
    {"line": "An AI agent doesn't replace you; it just does in seconds the work you spent years learning to avoid.", "marks": (8, 7, 6, 10)},
    {"line": "Give an AI agent a goal and it will move mountains; give it a vague goal and it will move them to the wrong address.", "marks": (9, 9, 9, 10)},
    {"line": "An AI agent is a genie that grants exactly what you asked for, which is why you should be terrified of asking.", "marks": (8, 8, 6, 10)},
    {"line": "The agent never gets tired, never gets bored, and never once asked for a raise — which is exactly why I can't stop checking its work.", "marks": (7, 8, 7, 10)},
    {"line": "An AI agent is the intern who knows everything, forgets nothing, and still needs you to explain what you actually want.", "marks": (8, 8, 7, 10)},
    {"line": "I hired an AI agent to save time, and now I spend all the time I saved watching it work.", "marks": (8, 9, 8, 10)},
    {"line": "An AI agent will happily do your job while you take the credit, and quietly wonder why you were ever needed.", "marks": (8, 8, 7, 10)},
    {"line": "An AI agent is proof that the hardest part of intelligence was never knowing things, but knowing what matters.", "marks": (8, 9, 8, 10)},
    {"line": "The agent did in one night what my team couldn't do in a month, then asked if there was anything else, like it hadn't just ended an era.", "marks": (8, 7, 7, 10)},
    {"line": "An AI agent doesn't dream of electric sheep; it dreams of clearer instructions.", "marks": (7, 8, 6, 10)},
    {"line": "Give an AI agent a goal and it will move mountains; give it a vague goal and it will move them to the wrong address — overnight, and without asking.", "marks": (10, 9, 9, 10)}]
def refuse_bad(line):
    sized = len(line)
    if sized < 1 or sized > 280:
        raise ValueError("line breaks the 280-character gate at " + str(sized))
    if not line.strip():
        raise ValueError("line is empty after trimming")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one row")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence: " + repr(line))
    return None
def choose_best(entries):
    best_line = None
    best_rank = None
    for entry in entries:
        text = entry["line"]
        refuse_bad(text)
        marks = entry["marks"]
        if len(marks) != 4:
            raise ValueError("each line needs four marks, one per brief criterion: " + repr(text))
        if any(mark < 0 or mark > 10 for mark in marks):
            raise ValueError("marks must sit between 0 and 10: " + repr(text))
        total = sum(marks)
        rank = (total, -len(text))
        if best_rank is None or rank > best_rank:
            best_rank = rank
            best_line = text
    return best_line
def store_winner(line):
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    saved = TARGET.read_bytes()
    digest = hashlib.sha256(saved).hexdigest()
    wanted = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != wanted:
        raise ValueError("entry.txt bytes drifted from the chosen line")
    decoded = saved.decode("utf-8")
    if decoded != line:
        raise ValueError("entry.txt text drifted from the chosen line")
    if len(decoded.strip()) < 1 or len(decoded.strip()) > 280:
        raise ValueError("entry.txt slipped outside its gate")
    if decoded.strip().find("\n") >= 0:
        raise ValueError("entry.txt must hold a single row")
    if decoded.count(".") != 1 or decoded[-1] != ".":
        raise ValueError("entry.txt must be exactly one sentence")
    lowered = decoded.casefold()
    if "ai agent" not in lowered:
        raise ValueError("entry.txt must be about an AI agent")
    print(line)
    print("sha256: " + digest + " (" + str(len(decoded)) + " chars)")
if __name__ == "__main__":
    store_winner(choose_best(CONTENDERS))
