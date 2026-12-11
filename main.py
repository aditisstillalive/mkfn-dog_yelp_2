"""make.fun entry: your dog's one-line Yelp review of living with you.

Writes one line to $OUTPUT_DIR/entry.txt (default /output). Gate: UTF-8,
1-199 characters, not blank. The judge reads only that line, A vs B.

Judge criteria, in order:
 1. A Yelp-style review of life with the owner, from the dog's point of view.
 2. A real laugh from a fresh observation (no walk puns, no kibble grumbles).
 3. Dog voice end to end: an animal reasoning about its house.
 4. Pinned to one household: a named habit, object or neighbour.
 5. Yelp shape (rating, verdict, reviewer habits) without crowding the joke.

Pass 1 candidates, one angle each:
 1. Fridge vs bin: she sniffs the cold box for five minutes, takes nothing;
    I do the same to the bin and I'm the bad dog.
 2. The crinkly blue jacket means walk... except it means bin night. Fooled
    nightly, will be fooled again.
 3. The man at No. 9 says hello to her every morning and has never once
    said hello to me, the obvious host.
 4. She stands in falling water every morning on purpose, then bathes me as
    a punishment.
 5. Drops cheese, says "leave it", then eats it herself.
 6. Owns forty socks, notices the one I take.
 7. Answers the doorbell on the TV never, the real one always; I do both.
 8. "Off the sofa" rule applies to exactly one resident.
Pick: 1. One reading, a habit every owner has, and the dog's comparison is
animal logic rather than a human wink.

Pass 2, after re-reading the brief ("the rating, the complaint, the thing it
keeps coming back for"; "reviewer habits"): pass 1 had a rating but no Yelp
habit, and "the bin" was any bin. Now the kitchen bin, and a Yelp "Update:"
tag that is a second laugh (the dog has learned nothing) instead of filler.
The trailing newline is dropped so the gate's character count stays exact.

Pass 3, after review: "Update: still a bad dog." echoed the punchline, so
the deadpan "I'm a bad dog." now lands it, and "Would sniff again." closes as
the Yelp verdict (the thing it keeps coming back for). "For five minutes"
went too: shorter setup, earlier laugh.
"""
import os

LINE = (
    "★★☆☆☆ Every night she opens the cold box, sniffs everything, takes "
    "nothing, shuts it. I do the exact same to the kitchen bin and I'm a bad "
    "dog. Would sniff again."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert 0 < len(line) <= 199, len(line)
    out = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
