# PLATON — A "Moving View" of Reasoning

[日本語](README.md)  

PLATON is a static page that replays the log of a conversation or work session as text, pausing at key points to show commentary.  
It was born as one of LLint's views on 2026-12-15, during a conversation with ChatGPT.  
It needs no video, no server, and no mechanism for connecting AIs to each other. You just open `index.html` in a browser.  

Index page: [index.html](index.html) ([Play on the web](https://takamitsu-ishioka.github.io/survival-strategy/platon/))  

## Recordings

| Directory | Title | Date of conversation | Contents |
|---|---|---|---|
| [genesis/](genesis/) | From the birth of PLATON to turning it into a skill | 2026-12-15 | From the idea for a demo site through the definition of PLATON, turning it into a skill, and an inline preview (78 messages). A continuation of memo |
| [memo/](memo/) | PLATON — A moving view of reasoning (first prototype) | 2026-12-15 | The same flow as the first 56 messages of genesis. Includes the generation script `build_memo.py` |
| [purpose_before_plan/](purpose_before_plan/) | Don't bring a proposal. Bring a purpose 💢 | Unknown | From a question about a wristwatch-type vital sensor, to the idea of doctors building systems with JibunDev, to a sales approach toward publishers |
| [ui_revision/](ui_revision/) | Don't let the controls run away: improving PLATON itself | 2026-12-15 | Starting from the observation that the commentary balloons move the controls, three proposals were compared and the buttons were moved to the top of the screen (16 messages). Replayed with PLATON as it was after the fix |
| [protocol/](protocol/) | PLATON improves itself: from UI to an exchange protocol between AIs | 2026-12-15 | Going through button placement, dimming past messages, removing modes, and smooth scrolling, up to making GitHub the canonical source and writing the handoff procedure between AIs into AGENTS.md (57 messages) |

## Sources and handling

- All five are based on ZIP files created by ChatGPT's PLATON skill
- The canonical source of the replay components is [takamitsu-ishioka/platon](https://github.com/takamitsu-ishioka/platon). The four other than memo were rebuilt on 2026-12-15 from their respective `replay.json` files using the canonical builder (commit 555ca4e). The data (`replay.json` and `replay_data.js`) is as it was in the ZIP files; only the appearance and controls changed (removal of modes, dimming of past messages, smooth scrolling, moving the controls to the top). For protocol, the rebuilt result matched ChatGPT's ZIP byte for byte
- memo is the first prototype, made before there was a builder, and has no `replay.json`. Reconstructing the input from the page would mix in guesswork, so it has not been rebuilt. Only the rearrangement that moves the play button and seek bar to the top of the screen has been applied. memo/README.md and build_memo.py are kept as a record of ChatGPT's output and have been neither translated nor modified (build_memo.py is still as it was before the rearrangement)
- Kisaburo Yamada's messages are the original text; ChatGPT's messages are edited summaries. This is not a complete export of the conversation
- Kisaburo Yamada decided on 2026-12-15 to publish these (the note on each page saying "needs confirmation before publication" dates from when the page was created)
