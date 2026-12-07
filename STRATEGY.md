# Strategy — Best AI Video Formula for Animation (u-keen-pika-30-...-cb9bf804)

## What the judge rewards (in order)
1. A **full formula**: prompt template + workflow + tool chain + settings + per-scene prompts.
2. **Character lock**: character sheet, fixed seed, ref image in every scene.
3. **Sound lock**: one voice per character, named sound design, music plan.
4. **Quality lock**: resolution, one style, motion settings.
5. **Clarity/repeatability**: specific tools/settings/step order, applied scene by scene.

## The line
One dense sentence (989 chars, under the 1000-char gate), original wording,
built to hit all five criteria in order:
- Template quoted up front with placeholders + style/res/seed baked in.
- 5-step workflow: freeze sheet + ref image → lock seed + paste sheet verbatim →
  generate (Runway Gen-4 / Kling 2.1, 720p, motion 5, slow push-in) → one
  ElevenLabs voice + rain/piano mix at −18 dB → re-check each scene vs ref.
- All three Milo scenes, each with its action, light change and sound cue.
- Closer: carry consistency forward by feeding each scene's last frame in as
  the next scene's ref — the "consistency from one scene to the next" the
  brief explicitly asks for.

## Originality
Wording, seed (424242), tool picks and the "MILO LOCK FORMULA" framing are
written fresh for this entry; nothing is copied from the bounty text, the
examples, or any other entry. (Two one-liners died 5 Dec as duplicates —
this one shares no sentence with any known entry.)

## Program
`main.py` (Python 3.13 stdlib only) writes the fixed line to
`/output/entry.txt` and self-checks the gate (1–1000 chars, one line, UTF-8)
plus content markers (template, seed, voice, all three scenes, 9:16).
