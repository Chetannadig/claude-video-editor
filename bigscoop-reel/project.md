# Big Scoop reel: edit session

**Goal:** 30 s premium Instagram reel

**Status:** final rendered with voiceover and music, at the owner's request after seeing the stills.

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
- **Audio (changes PROMPT.md's "no voiceover" rule, at the owner's request):** Indian-accent voiceover plus mild background music, in `edit/composition/assets/audio/` as `voice.flac` and `music.flac`.
  - Voice: computer-generated with Kokoro (Apache 2.0), Indian female voice `hf_beta`, hand-written Indian English pronunciation.
  - Music: original track written for this reel, 100 BPM, played with the FluidR3 GM sound library (MIT). It dips under the voice, resolves on the end card and fades over the last second.
  - On-screen names were re-timed to appear as they are spoken.

## Voiceover script
| Start | Line |
|---|---|
| 0.35 | Shivamogga, your scoop of happy is here! |
| 3.30 | Boba, your way! Milk boba, popping boba fizz, and boba slush. |
| 8.55 | Just dropped! Watermelon Fizz Boba. |
| 10.95 | And Ube Milk Boba. |
| 13.40 | Thick, chilled, loaded! Shakes, frappes, and hot coffee. |
| 16.95 | Bites worth sharing! Momos, corn dogs, fries, and more from our kitchen. |
| 23.45 | Scoops and sundaes, from tender coconut to rajbhog. |
| 26.85 | See you at Big Scoop Cafe, Shivamogga! |

## Open
- Owner to confirm that Shivamogga serves everything named in the reel (MENU.md is chain-wide).
