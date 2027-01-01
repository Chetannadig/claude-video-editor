# Big Scoop Cafe "Hmm" reel: project notes

**Output:** `edit/final.mp4`, 16.2 s, 1080x1920, 30 fps, H.264 + AAC.

## Decisions
- **Same audio, same beat points** as the reference reel. Every dish changes on a hum, and the logo lands on the deep hit at 12.6 s.
- **The joke is ours.** The hook is a chat: "Where are we eating?" and the dry reply "Hmm..". The food then answers it.
- **Real footage first.** The boba line-up, the blue fizz pour and the server are the cafe's own clips, sharpened and colour graded.
- **Added what the reference lacks:** dish names, the place, and a reason to share ("Send this to your Hmm.. friend"). Shares to friends are the action this idea suits best.
- **Kannada "Hmm"** on the last shot, for Shivamogga and Davangere viewers.
- **Logo in every frame** on a white card. It is the supplied file, never redrawn or recoloured.
- **Logo on the food too:** printed on the cups and the ramen bowl, on a pick in the burger and sandwich, and on the pizza board.
- **Movement in the generated shots:** the cheese stretches, the noodles lift, the sandwich pulls apart and the burger settles. Each is cut into two layers so the camera can move past it.
- **Names** come from the menu. Sandwiches are on the cafe website. No prices, offers or ratings.
- Key text stays clear of Instagram's buttons and caption.
- **No handle on the end card.** The cafe's two posters spell it differently (see below).

## Pictures
| Shot | Source |
|---|---|
| Hook background, boba line-up, blue fizz pour, server | Cafe's own video clips |
| Berry boba, brownie shake, corn dog, momos, fries | Cafe's own photos, with camera movement added |
| Burger, sandwich, pizza, ramen | **AI-generated** with an open image model (Z-Image-Turbo, Apache 2.0), run locally. These are not photos of the cafe's dishes |

## Sound
The audio is taken from the reference reel by another creator, as requested, turned down 1.2 dB to avoid clipping. It is not licensed for this reel. The safest way to post is with Instagram's own "Use audio" button on the original reel.

## Files
| Path | What it is |
|---|---|
| `SCRIPT.md` | What makes the reference work, and the scene table |
| `edit/composition/index.html` | Lettering, chat and end card (HyperFrames + GSAP) |
| `edit/composition/assets/js/scenes.js` | All timings |
| `edit/composition/assets/video/base.mp4` | The picture track underneath |
| `edit/final.mp4` | Finished reel |

## Checked on the finished file
- 486 frames, 16.2 s, no black or frozen frames.
- Logo found in all 486 frames.
- Audio matches the reference exactly, with no delay. Loudness -14.5 LUFS, peak -1.2 dBFS.
- Dishes change at 3.43, 4.73, 5.97, 7.17, 8.43, 9.67 and 10.87 s, on the seven hums. The logo lands at 12.6 s.

## Please confirm
- **Instagram handle:** one poster says `@bigscooopcafe.shivamogga`, the other `@bigscoopcafe.shivamogga`.
- **Kannada text** on the server shot: ask a Kannada reader to check it.
- **People on camera:** make sure the staff shown are happy to appear.
