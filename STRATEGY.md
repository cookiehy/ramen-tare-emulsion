# Strategy

## Approach

The brief wants one line, 200 characters or fewer, that gives a complete ramen recipe someone could cook tonight: broth, noodles and timing, seasoning, toppings, and one memorable trick. The judge rewards cookable concrete detail and penalizes vague slogans.

## Why this trick

The trick is emulsifying the tare — white miso, sesame paste and chili oil whisked with hot noodle water — before the stock goes in. That is a real technique (the starchy water makes the broth glossy and clinging) and it is the step most home recipes skip, so the line teaches something while it lists. Noodle time (90 seconds) and egg time (6½ minutes) give the concrete numbers the brief asks for.

## Final line

Whisk white miso, sesame paste and chili oil with hot noodle water into a glossy tare, pour over chicken-ginger stock, add ramen cooked 90 seconds, a 6½-minute egg, scallions and corn.

Character count: 184 (one line, within the 200 limit).

## Revision record

- Draft 1 (196 characters): "Simmer chicken stock with ginger, garlic and white miso, cook fresh ramen 90 seconds, top with a jammy egg, scallions, chili oil and sesame, and finish with hot noodle water whipped into the tare."
- Ran `MAKEFUN_OUTPUT_DIR=/tmp/ramen-bowl-v1-out python3 main.py` and counted 196 characters. It is cookable but the trick arrives last as an afterthought, "jammy" gives no egg timing, and it nearly touches the cap.
- Revision: led with the tare emulsion so the trick is the first thing read, named sesame paste instead of sesame, gave the egg its 6½ minutes, added corn for sweetness and colour, and cut garlic to keep one clear flavour line.
- Re-ran `MAKEFUN_OUTPUT_DIR=/tmp/ramen-bowl-v1-out python3 main.py`; final output is 184 characters, verified at most 200. A docstring character count was then corrected from 196 to the measured 184.

## Verification

After the revision the entry was run once more and the output file read back: it prints the final line exactly as above, one sentence, with broth, seasoning, noodle and egg timings, toppings and the emulsion trick all present.
