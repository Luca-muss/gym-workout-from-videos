---
name: roblox-game-gym
description: Roblox game-dev methods for making 3D models that match a reference picture, consistent UI icons, spotting visuals that look AI-made, finding forgettable gameplay, and generating game ideas. Use when working on a Roblox game's models, icons, UI polish, player experience or concept.
---

# Roblox game gym

Pick the one method that fits the request. Look at the actual game (screenshots, scripts, place files) before judging it; if you cannot, say so and ask for them.

## 1. Match a 3D model to a picture (Black Shape Method)

1. Get a straight side-on reference on a plain or transparent background. Not an angled view.
2. Render the model from the same side with an orthographic camera, also on a plain or transparent background.
3. Run `python3 scripts/silhouette_diff.py reference.png render.png diff.png` (needs Pillow and numpy).
4. Look at `diff.png`: black matches, red is missing from the model, blue is extra. Fix the biggest red areas first, then blue.
5. Repeat for at least three rounds. Do not start colour or materials until the outlines match.
6. Check front and top views too. A matching side outline says nothing about thickness or detail inside the outline.
7. Before import, keep each mesh at or below 20,000 triangles; Studio decimates meshes above that.

The script lines up the two outlines by position and height, so it does not detect wrong overall size. Prefer transparent images: on a solid background, any part close to the background colour is read as a hole. If you see white gaps inside the object in `diff.png`, change the background colour and rerun.

## 2. Consistent icons (reference pack method)

1. Study an existing icon pack whose licence allows this use. Check the licence first.
2. Write a style guide: outline weight and colour, palette, shading, light direction, corner shape, perspective, padding, canvas size.
3. Give the image generator that guide, plus sample icons if the licence allows, and request only the missing icons.
4. Put old and new icons side by side at in-game size. Redo any that stand out.

## 3. AI slop test

Review the game as a 16-year-old player who assumes every game is AI-made. List each visual giveaway with where it appears: generic UI, mixed art styles, models that do not fit the game's look. Rank by how noticeable they are, fix the biggest, then review again. Aim for one clear identity, not more decoration.

## 4. Next-day test

Walk through the first session as two best friends playing for the first time. List the moments they would talk about at school tomorrow and the ones they would forget. Improve or cut the forgettable ones.

## 5. Unusual jobs idea method

Research 15 unusual real jobs. Take the most stressful, funny or satisfying task from each. Turn the best five into multiplayer concepts, each with: core loop, why friends are needed, what goes wrong, and the smallest version to test. Search for similar Roblox games before recommending one.

## Limits

Methods 3 and 4 are simulated opinions, not playtest data. Research on how well AI personas match real users is mixed. Use them to find things to test, then watch real players. Never report simulated reactions as player feedback.
