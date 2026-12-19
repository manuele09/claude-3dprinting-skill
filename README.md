# claude-3dprinting-skill

A [Claude Code](https://code.claude.com) skill that works as a knowledge base for designing FDM 3D-printed
parts. The content is written in Italian.

Topic cards (hooks, hinges, snap-fits, springs…) are distilled from design videos and guides: each card
keeps only the final construction, the reason behind each feature and a parametric recipe expressed in
process terms (layer height, line width, perimeters), never the example's absolute dimensions. Claude
reads the index and loads only the cards a request needs; when a topic is missing it searches known
channels and YouTube, proposes videos, studies the chosen one and writes a new card.

Modelling, printability (DFM) and strength (FEA) checks are delegated to the
[text-to-cad](https://github.com/earthtojake/text-to-cad) plugin.

## Layout

| Path | Content |
|---|---|
| `SKILL.md` | Skill entry point: when to use it and the procedure |
| `INDICE.md` | Index of cards and rules |
| `schede/` | Topic cards, plus `_modello.md` (card template) |
| `regole/` | Cross-cutting design rules |
| `fonti/youtube/`, `fonti/web/` | One note per studied source: what it covers, which cards it fed |
| `fonti/registro.md` | History of every evaluated source: candidate, studied, partial or rejected, and what it fed |
| `fonti/lacune.md` | Missing topics: expected, searched without a source, filled |
| `fonti/cataloghi/` | Video lists of the monitored channels (no Shorts) |
| `studia-video.md` | How to study a source and turn it into a card |
| `strumenti/db.py` | All mechanical steps: search with status, registry, notes, index, consistency check, transcripts with timestamps, quotes, contact sheets, frames |
| `tests/` | Offline tests for `db.py` (`python3 -m unittest discover tests`) |
| `prove/` | Test models built from the cards |

Third-party material (transcripts, video frames) is kept locally in `fonti/_media/` and is not part of
the repository; cards link to the videos with timestamps instead.

## Install

```bash
git clone git@github.com:manuele09/claude-3dprinting-skill.git
ln -s "$PWD/claude-3dprinting-skill" ~/.claude/skills/3dprinting
claude plugin marketplace add earthtojake/text-to-cad#latest
claude plugin install text-to-cad@earthtojake
```

`strumenti/db.py` needs Python 3.10+; the commands that reach YouTube also need `yt-dlp` (with a
JavaScript runtime such as Deno) and `ffmpeg`. If `uv` is installed, the transcript fallback runs
`uvx --from youtube-transcript-api`, which downloads that package on first use.

Every claim in a card is tagged with its origin (said, seen, measured, deduced, checked in CAD, checked
by printing) and, when it comes from a video, links to the exact minute. `db.py verifica` checks these
links in both directions.
