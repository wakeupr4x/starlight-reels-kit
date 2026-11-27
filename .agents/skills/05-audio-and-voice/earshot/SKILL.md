---
name: earshot
description: Make sounds with earshot whenever a product, game, page, animation or film needs a sound and no recording is at hand - interface sounds, foley, ambience beds, game sounds, drums, motion-design effects, and build what the catalogue lacks from recorded parts. Listen with earshot whenever you must judge, choose, trim, verify or compare sound you cannot hear, review a soundtrack or video audio, A/B a mix change, or give a code-made film its sound effects from the shipped bank (earshot sfx / kit). Use it before telling anyone how audio sounds.
---
# earshot: making and hearing sound

```bash
pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor
```

* `earshot make "WORDS" -o sounds/success.ogg`
* `earshot make --set ui|game|arcade|film -o FOLDER --format webm,mp3 --sprite sprite`
* `earshot kit init --preset calm|crisp|minimal|launch -o audio/kit.json`
* `earshot timeline film.mp4 --cues cues.json` / `earshot critique film.mp4`
