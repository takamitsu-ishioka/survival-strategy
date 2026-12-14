# PLATON — A "Moving View" of Reasoning

[日本語](README.md)  

PLATON is a static page that replays a log of a dialogue or work session as text, stopping at key points to show commentary.  
It was born on 2026-12-15, during a dialogue with ChatGPT, as one of LLint's views.  
It needs no video, no server, and no mechanism for connecting AIs to each other. All you do is open `index.html` in a browser.  

Index page: [index.html](index.html) ([play on the web](https://takamitsu-ishioka.github.io/survival-strategy/platon/))  

## Recordings

| Directory | Title | Date of dialogue | Contents |
|---|---|---|---|
| [genesis/](genesis/) | From the Birth of PLATON to Turning It into a Skill | 2026-12-15 | From the idea of a demo site through the definition of PLATON, turning it into a skill, and an inline preview (78 messages). A continuation of memo |
| [memo/](memo/) | PLATON — A Moving View of Reasoning (first prototype) | 2026-12-15 | The same flow as the first 56 messages of genesis. Includes the generation script `build_memo.py` |
| [purpose_before_plan/](purpose_before_plan/) | Don't bring a proposal. Bring a purpose 💢 | Unknown | From a question about a wristwatch-type vital sensor, to the idea of doctors building systems with JibunDev, to a sales approach for publishers |
| [ui_revision/](ui_revision/) | Don't let the control buttons get away: improving PLATON itself | 2026-12-15 | Starting from the observation that the commentary balloons move the control buttons, three options were compared and the buttons were moved to the top of the screen (16 messages). It is replayed on the fixed version of PLATON |

## Provenance and handling

- All four are expanded from ZIP files made by ChatGPT's PLATON skill
- On 2026-12-15, the same fix as in ui_revision (moving the play button and seek bar above the screen and commentary) was also applied to the index.html of the three recorded earlier. Only the order of the parts was changed; the text, data, replay.js, and style.css remain as they were in the ZIP files. The order after the fix was confirmed to match the index.html of ui_revision. memo/build_memo.py still has the order from before the fix
- Yamada Kisaburo's messages are the original text; ChatGPT's messages are edited summaries. These are not complete transcripts of the conversations
- The playback engine `replay.js` and `style.css` are byte-for-byte identical across all four (confirmed on 2026-12-15)
- Yamada Kisaburo made the decision to publish on 2026-12-15 (ui_revision on the same day) (the note on each page saying "needs to be checked before publication" dates from when the page was made)
- memo/README.md and build_memo.py are records of ChatGPT's output, so they have been neither translated nor modified
