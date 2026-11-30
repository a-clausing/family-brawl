# Family Brawl: high-detail sprite sheet prompt (Nov 29 2026)

Why: the one-image prompt (`sprite-sheet-prompt.md`) packs ~90 frames into one ~1536×1024 picture, so a fighter comes out
~130 px tall with a ~15 px face; no game setting can add detail that isn't drawn. This version splits the same sheet into
14 pictures of 3–8 frames so each fighter is ~400–500 px tall. Do all 14 in one chat, attach `style-reference.png`, and
attach picture 1 (idle) to every later one. Sizes don't have to match between pictures: the pipeline lines them up.
Same frame counts and order as the standard layout, so `stdsheet.LAYOUT` names still apply once the pictures are stitched
(not built yet: the first HD sheet will need a stitch step or a per-picture cutter). Game side: branch `hd-test`.

## Part 1 (every picture)
```text
Create part of a 2D fighting-game SPRITE SHEET for one character, as LARGE and DETAILED as possible.

CHARACTER: [NAME] — [short description: body type, clothing, colors, personality]
SPECIAL MOVE: [name] — [what they do, and what they throw/send out, if anything]
SUPER MOVE: [name] — [what they do, step by step, and what it sends out]

STYLE AND PROPORTIONS (most important): match the attached reference image. Detailed, high-resolution 2D fighting-game art (NOT pixel art, NOT low-res): smooth shading, clean outlines, and a clearly drawn FACE with visible eyes, eyebrows, nose and mouth and a readable expression. REALISTIC body proportions: about 7 heads tall, normal-sized head, long legs, athletic build. No chibi, big-head, cute or 8-bit/16-bit sprite proportions. For a monster or animal, keep its natural proportions. If another image of this character is attached, it must be the exact same character: same face, outfit, colors and art style.

SIZE: make the character as BIG as the image allows. Each frame should fill most of the image's height, with only a small margin above the head and below the feet.

BACKGROUND: one flat, solid [BRIGHT BLUE #0000FF / BRIGHT GREEN #00FF00 / BRIGHT MAGENTA #FF00FF] filling the entire image. No gradient, texture, floor, shadows or vignette. Use the color that does NOT appear anywhere on the character or their effects.

STRICT RULES
- NO text, letters, numbers, labels, arrows, borders, boxes, grid lines or logos anywhere.
- Every frame shows the SAME character at the SAME size, facing RIGHT.
- Leave a clear gap of background between frames; frames and effects never touch or overlap.
- Nothing cut off at the edges; leave a margin all around.
- All frames in a row stand on the same invisible baseline (feet level), except jumps, rolls and falls.
- Effects stay close to the body; thrown objects and big effects are drawn alone in their own frames.
- Crisp outlines, no soft glow bleeding into the background.
- Wide landscape image at the HIGHEST resolution available.

THIS IMAGE SHOWS ONLY:
```

## Part 2 (one per picture)
```text
1.  IDLE — 6 frames in one row: fighting stance, slight breathing.
2.  WALK — 8 frames in 2 rows of 4 (read left to right, top row first): one full step cycle.
3.  JUMP — 6 frames in one row: crouch to take off, rising, top, falling, landing, stand.
4.  DUCK (3 frames: crouching low, head tucked), then LOW JAB (3 frames: punching while ducking) — one row.
5.  BLOCK (2 frames: arms up guarding), then PUNCH (4 frames: guard, wind-up, full reach, back) — one row.
6.  ROLL — 6 frames in one row: tuck, tumble forward, come back up.
7.  KICK (4 frames: guard, chamber, full extension, back), then JUMP KICK (3 frames, in mid-air) — one row.
8.  THROW (3 frames: grab, hold, toss), then HIT (3 frames: flinching backward) — one row.
9.  KNOCKED DOWN — 4 frames in 2 rows of 2: falling backward, then lying flat on the ground.
10. Top row: GET UP (4 frames: from lying down back to standing). Bottom row: VICTORY (3 frames: celebrating).
11. SPECIAL — 6 frames in one row: the special move from wind-up to follow-through.
12. Top row: SPECIAL OBJECT flying alone (3 frames). Bottom row: SPECIAL IMPACT burst alone (2 frames).
13. SUPER — 8 frames in 2 rows of 4: wind-up, a big dramatic POWER POSE facing the viewer, release, recover.
14. Top row: SUPER OBJECT/EFFECT alone (3 frames). Bottom row: SUPER IMPACT explosion alone (3 frames).
```

Card: still one separate image (`card-prompt.md`).
