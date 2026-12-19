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
| `fonti/youtube/` | One note per studied video: what it covers, which cards it fed |
| `fonti/registro.md` | History of every evaluated video: studied, partial or rejected, and what it fed |
| `fonti/lacune.md` | Topics searched without finding a good source |
| `fonti/cataloghi/` | Video lists of the monitored channels (no Shorts) |
| `studia-video.md` | How to study a video and turn it into a card |
| `strumenti/video.py` | Helper: search, channel catalog, transcript, contact sheets, frames (yt-dlp + ffmpeg) |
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

`strumenti/video.py` needs `yt-dlp` (with a JavaScript runtime such as Deno) and `ffmpeg`; `uv` is used
for the transcript fallback.
