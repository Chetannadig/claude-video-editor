# Big Scoop Cafe menu reel: project notes

**Output:** `edit/final.mp4`, 45 s, 1080x1920, 30 fps, H.264 + AAC.

## Decisions
- **Idea:** the three O's in the logo (magenta, gold, cyan) become 3D rings. A boba pearl bursts into them, they frame each dish, and the O's in the headlines are drawn as the same rings.
- **White background** in every frame. Colour comes from the food, the rings and a pale disc behind the hero dish.
- **Logo in every frame:** opening, header and finale use one logo element that never leaves the screen. It is the supplied PNG, sharpened for size and never redrawn or recoloured.
- **Logo on every item:** white label on cold drinks; printed on the coffee cup, ramen bowl, sleeves and tub; repeated round the pizza paper; on a pick in the burger, sandwich and momos.
- **All drink families in one frame:** nine families circle on a carousel and stay in view, then snap into a labelled 3x3 frame that holds for about two seconds.
- **Names** come from the menu. Sandwiches are on the cafe website, not in the menu file. "One café. Many cravings." is the website's own line.
- **No prices, offers or ratings.** Everything shown is vegetarian.
- Key text sits between y 250 and 1590, clear of Instagram's buttons and caption.

## Pictures
AI-generated for this reel in the style of the supplied photos and menu, with an open image model (Z-Image-Turbo, Apache 2.0) run locally. The brownie shake starts from the cafe's own photo. They show what is on the menu but are not photos of the cafe's actual dishes.

## Sound
- **Voice:** synthetic Indian-English female voice (Kokoro for the speaker, Pocket TTS for delivery). No real person was cloned.
- **Music and effects:** composed for this reel, 100 BPM, so there is no licence to clear. The music dips under the voice.

## Files
| Path | What it is |
|---|---|
| `SCRIPT.md` | Script, scene by scene |
| `edit/composition/index.html` | The reel (HyperFrames + GSAP) |
| `edit/composition/assets/js/scenes.js` | All seven scenes on one timeline |
| `edit/composition/assets/js/kit.js` | Rings, bursts, headlines |
| `edit/composition/assets/img/` | Prepared pictures |
| `edit/composition/assets/audio/mix.flac` | Final mix |
| `edit/final.mp4` | Finished reel |

## Checked on the finished file
- 1,350 frames, 45.0 s, no black or frozen frames, background is pure white.
- Logo found in all 1,350 frames; food rushes past behind it for about a second in the finale.
- Loudness -14.3 LUFS, peak -1.6 dBTP. Sound lines up with the picture.
- A speech recogniser understood the voiceover in every scene.

## Please confirm
- The menu file is chain-wide: remove anything the Shivamogga outlet does not serve.
- The Instagram handle and the address on the last frame.
- All five pizza names appear over one pizza picture.
