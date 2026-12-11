"""One error message for an everyday human problem.

Draft candidates, judged against the brief (single sentence, 25 words or
fewer, realistic deadpan error code that feeds the joke, instant
recognition, funniest words late, good-natured):

1. "ERR_BRAIN_404: Entered kitchen successfully, but the reason for
   entering could not be found."
   Instantly relatable and 404 feeds it, but kitchen-forgetting is the
   most obvious take in the field; thousands will submit a variant.
2. "ERR_SOCKS_404: Pair not found; one sock returned from the wash with
   no forwarding address."
   Clean, but lost-sock is a stock gag.
3. "Error 409 Conflict: You need reading glasses to find your reading
   glasses."
   A borrowed classic; brief rewards fresh over familiar.
4. "ERR_TUPPERWARE_404: Lid found, container found, but never in the
   same lifetime."
   Fresh and specific; "lifetime" lands well, code is only decorative.
5. "ERR_SLEEP_503: Service unavailable; brain has replayed an awkward
   conversation from 2017 instead."
   Specific and painful-funny; 503 does feed it. Strong runner-up.
6. "ERR_FRIDGE_404: Opened three times; the snack you want still has
   not spawned."
   "Spawned" is fresh, but gaming slang may not land on first read.
7. "Error 0x5EED: Plant watered faithfully for months; has chosen today,
   your holiday, to die."
   Lived-in, but the code is a pun, not deadpan-realistic.
8. "ERR_302_LAUNDRY: Clean clothes redirected from the dryer to the
   chair, where they now live."
   302 (redirect) genuinely feeds the joke; laundry-chair is a known
   meme, though the wording is tight and "live" lands last.
9. "Error 429: Too many tabs open; the music is coming from one of them."
   Relatable, but it is a computer problem, not a real-life one.
10. "Error 0x800705B4: The fitted-sheet corner you just tucked in has
    popped off out of spite."
    Very specific physical struggle, "spite" is a strong final word;
    the hex code is realistic but does not feed the joke.

Initial pick: candidate 8 -- the redirect code doing double duty is the
kind of detail the brief explicitly rewards.

Revision: on reflection the laundry chair is a well-worn meme, and in a
field of thousands a fresher physical struggle should outrank it.
Candidate 10's fitted sheet is that struggle; its only weakness was a
decorative hex code. Giving it "409 Conflict" instead fixes that -- the
code now names exactly what the two corners are doing -- and "has
resigned in protest" personifies the opposite corner more sharply than
"popped off out of spite", with the funniest word still last. Twelve
words, one sentence, recognised on first read by anyone who has ever
made a bed.
"""

import os

TEXT = (
    "Error 409 Conflict: Fitted-sheet corner secured; "
    "opposite corner has resigned in protest."
)

assert 1 <= len(TEXT) <= 180, len(TEXT)
assert "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
