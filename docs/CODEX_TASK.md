# Codex Handoff — Lolo Blockout

## Read first
- `characters/LOLO_CHARACTER_BIBLE.md`
- `blender/LOLO_MODEL_BRIEF.md`
- `docs/WORKFLOW.md`

## Immediate task
Prepare the local Blender environment to run `scripts/build_lolo_blockout.py` and inspect the generated provisional blockout.

Command (from repository root):
```bash
blender --background --python scripts/build_lolo_blockout.py
```

The script saves a new `lolo_blockout.blend` and is intentionally a rough proportion study. Do not overwrite any existing Blender project. The generated character is NOT approved and must not be treated as a final design.

## Required next actions
1. Check whether `characters/references/lolo-approved-2d.png` exists.
2. If missing, stop before claiming a reference-matched model; ask the user to add the previously approved 2D image.
3. If present, compare silhouette, face markings, cap, plaid clothing, shirt, tie, satchel, and prop placement against it.
4. Adjust the blockout and create front, side, and back preview renders.
5. Report exact local output paths and any issues. Do not upload large renders or caches to Git.
6. Wait for user approval before detailed sculpting, rigging, or final materials.

## Safety
- Never overwrite the user's existing project files.
- Never commit secrets, private data, unlicensed assets, render caches, or large videos.
- Do not install paid add-ons or services.
