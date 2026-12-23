# Design: premium cafe

Feel: a boutique dessert bar at night. Calm, rich, confident. The food is the hero.

## Colours
| Use | Hex |
|---|---|
| Background (deep aubergine) | #1B0F24 |
| Background glow | #3A1C4F |
| Cream (cards, logo plaque, text on dark) | #F7F0E3 |
| Gold (rules, frames, small caps) | #C9A45C |
| Berry accent (one word per scene at most) | #D6457F |

## Type (assets/fonts/)
- Headlines: Playfair Display 800, 96-120 px, cream.
- Labels: Poppins 600, 34 px, uppercase, letter-spacing 0.22em, gold.
- Body: Poppins 400, 38 px minimum.

## Layout
- Safe area: x 80-1000, y 250-1500. Instagram covers the rest.
- Photos sit in an arch-topped card (920x1100) with a 2 px gold frame, inset 14 px,
  and a soft deep shadow. Behind it: the same photo, blurred and darkened to 25%.
- Logo always sits on a cream plaque (its tagline is dark and vanishes on aubergine).

## Motion
- Easing: expo.out for entrances, power2.inOut for camera moves.
- Every photo gets a slow push-in (scale 1.00 to 1.08) with a slight drift.
- Headlines rise from behind a mask, letters staggered 0.02 s. Gold rules draw on.
- Transitions: arch-shaped wipe or a soft gold light sweep, 0.4 s.
- Particles: a few slow gold dust specks and boba pearls, low opacity.

## Photo grade
Slightly warm, gentle contrast, +8% saturation, soft vignette. These are phone shots:
correct the white balance so plates look clean and the food looks true to life.

## Never
Neon rainbow text, spinning or bouncing photos, emoji, more than two fonts,
more than one new element entering at a time, hard flashes.
