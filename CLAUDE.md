# Jesus Russian: scripts only

## Role in this project
Claude writes and checks the Russian scripts. Muse makes the videos from `handoff/MUSE_HANDOFF.md`, and Muse suggests channel names. Do not render video or call paid APIs unless asked.

## Working style
- Reply in simple desi Hinglish, short.
- The user opens a fresh session each time to save tokens and keeps the model on Sonnet 5.5. Read only the files the task needs; do not read the whole handoff, its appendices or old scripts without a reason.

## Script rules (details: `handoff/spec.md` section 3)
- Russian, direct "ты", gentle. About 100-105 words per minute; 60 min is 36-43K characters.
- Hook and "Аминь" CTA in the first lines. Loop blocks: re-hook, recognition, reframe, declaration, body action, bridge.
- One theme per video, explored from different sides, with small concrete scenes. No sentence more than 3 times in a video.
- No guaranteed money, cures or outcomes, no threats, no donation requests, no claim of a real divine message.
- Never use an existing channel's name.

Save new scripts in `scripts/`.
