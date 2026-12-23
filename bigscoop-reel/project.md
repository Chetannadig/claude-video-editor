# Big Scoop reel: edit session

**Goal:** 30 s premium Instagram reel

**Status:** final reel with music, no voiceover.

## Decisions
- **Handle:** `@bigscoopcafe.shivamogga`, confirmed by the owner. The ice cream poster spells it with three o's.
- **Build:** HyperFrames 0.10.65 + GSAP 3.15.1. `edit/composition/index.html` mounts one file per scene from `compositions/`.
- **Timing:** script times kept on the 100 BPM grid. Each 0.4 s transition is centred on its cut. Transitions alternate arch wipe and gold light sweep.
- **Card size:** about 676x800 to 680x907, not 920x1100, which left no room for text in the safe area.
- **Names:** POPPING BOBA FIZZ and BOBA SLUSH (menu wording), UBE MILK BOBA (not "Ube Boba"), FROM OUR KITCHEN (the paneer dish is not on the menu, and "fresh" is a claim).
- **Watermelon and ube:** cut out of the full posters so the drinks are whole and no poster text shows. The poster's "Ube Milk Boba" label covered a strip of the left glass's edge. That strip was rebuilt from the same glass's pixels just above and below. No AI generation.
- **Break-out cream:** matcha and brownie shake use a mask of the same photo, aligned to it, so the cream rises over the arch.
- **Brownie shake:** the source photo cuts off the glass foot. The camera starts on the drips, rises to the cream, then pulls back to all of the photo.
- **Edge-to-edge dishes** (both momos, fries, paneer): full photo width, shallow arch, and a small pull-back instead of a push-in so nothing is cropped.
- **Scoops:** full-width strips that pan, poster banner trimmed, two flavour names at a time.
- **Grade:** baked into copies in `edit/composition/assets/img/`: white balance from the plate or wall, gentle contrast, +8% saturation. Originals untouched.
- **Fonts:** private family names (BSC Display, BSC Text) from `assets/fonts/`, so a missing file shows up instead of being swapped silently.
- **Logo:** original PNG at its real 588 px width, on the cream plaque.
- **Audio:** music only. A voiceover version was made and then dropped at the owner's request; it is in git history (commit 6e25b79).
  - Original track written for this reel, 100 BPM, source in `edit/music/compose.py`. Marimba, kalimba, electric piano and guitar from the FluidR3 GM library (MIT); drums, bass, pads and transition swells synthesised.
  - Follows the picture: pearl notes on the hook, groove lands on the first arch wipe (3.0 s), chord change on every scene, a hit and soft swish on each dish card, a one-beat breath before the big wipes, bells on the logo.
  - Mastered to about -14 LUFS. Fades over the last second.
- **On-screen names:** back on the beat (they had been timed to the voice).

## Open
- Owner to confirm that Shivamogga serves everything named in the reel (MENU.md is chain-wide).
