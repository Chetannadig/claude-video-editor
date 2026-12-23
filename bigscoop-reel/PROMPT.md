# Paste this into Claude Code (run it inside bigscoop-reel/)

Create a premium Instagram reel for our cafe, Big Scoop Cafe (Shivamogga).

Before writing any code, read DESIGN.md, SCRIPT.md and MENU.md in this folder and
look at every image in assets/. Use the hyperframes and gsap skills (HTML + GSAP
motion graphics). This is a motion-graphics build from stills: no footage, no
voiceover, no transcription, no AI-generated images or video.

Output: edit/final.mp4, 1080x1920, 30 fps, exactly 30 s, H.264 + AAC (silent track if
there is no music).

Work in this order and stop where told:
1. Tell me your plan and anything in SCRIPT.md that will not work. Wait for my OK.
2. Build the composition in edit/composition/, one sub-composition per scene.
3. Render one still from the middle of each scene into edit/stills/. Check each one
   yourself for cropped food, stretched images, text overflow, fallback fonts and text
   outside the safe area. Fix, then show me. Wait for my OK.
4. Render edit/final.mp4, verify size, duration and fps with ffprobe, and report.

Hard rules:
- No prices anywhere.
- Use only item names from MENU.md. Never invent offers, ratings or claims.
- Never redraw, recolor or retype the logo. Use assets/logo/logo-transparent.png.
- Never stretch or distort a photo. Crop only, and keep the whole dish visible.
- Fonts come from assets/fonts/ via @font-face. No web font links.
- Record decisions in project.md.
