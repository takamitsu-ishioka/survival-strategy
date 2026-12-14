# PLATON — A "Moving View" of Reasoning

[日本語](README.md)  

PLATON is a static page that replays dialogue and work logs as text, pausing at key points to show explanations.  
It was born on 2026-12-15, in a conversation with ChatGPT, as one of the views of LLint.  
No video, no server, and no mechanism for connecting AIs to each other is needed. Just open `index.html` in a browser.  

Index page: [index.html](index.html) ([play on the web](https://takamitsu-ishioka.github.io/survival-strategy/platon/))  

## Contents

| Directory | Title | Dialogue date | What's inside |
|---|---|---|---|
| [genesis/](genesis/) | From the Birth of PLATON to Turning It into a Skill | 2026-12-15 | From the concept of a demo site to the definition of PLATON, turning it into a skill, and an inline preview (78 messages). A continuation of memo |
| [memo/](memo/) | PLATON — A Moving View of Reasoning (the first prototype) | 2026-12-15 | The same thread as the first 56 messages of genesis. Includes the generation script `build_memo.py` |
| [purpose_before_plan/](purpose_before_plan/) | Don't Bring a Plan. Bring a Purpose 💢 | Unknown | From a question about a wristwatch-type vital sensor to the idea of doctors building systems with JibunDev, and the sales approach toward publishers |

## Provenance and handling

- All three are ZIPs created by ChatGPT's PLATON skill, extracted as they were. They have not been modified
- Yamada Kisaburo's messages are the original text; ChatGPT's messages are edited summaries. This is not a complete export of the conversations
- The playback engine `replay.js` and `style.css` are byte-for-byte identical across all three (confirmed on 2026-12-15)
- Yamada Kisaburo decided on publication on 2026-12-15 (the note on each page saying "needs review before publication" dates from when the page was created)
- memo/README.md and build_memo.py are records of ChatGPT's output, so they have been neither translated nor altered
