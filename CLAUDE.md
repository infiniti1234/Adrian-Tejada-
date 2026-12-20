# Learner notes (Japanese, JIL method)

Skills in `.claude/skills/`: jil-coach, jil-deck-maker, jil-sentence-breakdown, jil-speech-compare, jil-creator-finder.
Learner data lives in `JIL-decks/` (known-words list, settings, decks). Run the deck-maker with `JIL_DECKS_DIR` set to that folder.
Built `.apkg` files and audio clips stay out of git (they contain the creator's audio); card data and code are committed.

## Where they are
- Main creator: Hikaru (ヒカル), standard Japanese with Kansai mixed in. Wants upbeat, chatty energy.
- Finished Kaishi 1.5k (April) and mines from games; never did the Hikaru 500 (`hikaru500: false`).
- About 2,000 known words; roughly 1,000 kanji.

## Preferences
- Card front: the creator's real line (with its clip) wherever it follows the one-new-word rule, and the written sentence on the back as an example (`video_front: mix`).
- No cards for English loanwords in katakana (`english_loanwords: skip`). Katakana words that are Japanese (ノリ, ネタ, ボロクソ) still get cards.
- They'll say which generated cards they already know; delete those.
- Video recommendations: self-contained videos that don't need prior context (no crew storylines). If a recommended video continues an earlier one, give the earlier video too.
- YouTube blocks downloads from cloud sessions, so they send the video's audio file; use `scripts/video.py words` for the transcript and timings.
