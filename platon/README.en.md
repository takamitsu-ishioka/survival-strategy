# PLATON — a "moving view" of reasoning

[日本語](README.md)  

PLATON is a static page that replays a log of a conversation or piece of work as text, pausing at key points to show commentary.  
It is one of the views of LLint, and was born on 2026-12-15 in the course of a conversation with ChatGPT.  
No video, no server, and no mechanism for connecting AIs to each other is needed. You just open `index.html` in a browser.  

Index page: [index.html](index.html) ([Play on the web](https://takamitsu-ishioka.github.io/survival-strategy/platon/))  

## Recordings

| Directory | Title | Date of conversation | Contents |
|---|---|---|---|
| [genesis/](genesis/) | From the birth of PLATON to turning it into a skill | 2026-12-15 | From the concept of a demo site through the definition of PLATON, turning it into a skill, and an inline preview (78 utterances) |
| [purpose_before_plan/](purpose_before_plan/) | Don't bring a plan. Bring a purpose💢 | 2026-12-15 | From a question about a wristwatch-type vital sensor, to the idea of doctors building systems with JibunDev, to a sales approach for publishers |
| [onion/](onion/) | The Birth of the Onion ―― The Day JibunDev's Architecture Grew on Its Own | 2026-12-15 | From a draft of module relationships, to reconceiving LLint as the shell of the world model (superego), to a four-layer onion of JibunDev Kernel, LLint, Ghost, and PLATON. Covers how it connects with the outside world and a (still unverified) security hypothesis (26 messages, 8 figures) |
| [worldview/](worldview/) | What changes people's worldview is stories | 2026-12-15 | From the worry about whether ordinary users can draw out JibunDev's power, through a dialogue design that answers first and then leaves another branch available, the idea of making PLATON a showcase, worldviews changed by stories, to the idea of PLATON as a general-purpose front end (14 messages). The Excel dialogue example is fictional |
| [ui_revision/](ui_revision/) | Don't let the control buttons run away: improving PLATON itself | 2026-12-15 | Starting from the observation that the commentary speech bubbles make the control buttons move, three options were compared and the buttons were moved to the top of the screen (16 utterances). Replayed with the PLATON as it was after the fix |
| [protocol/](protocol/) | PLATON improves itself: from the UI to an exchange protocol between AIs | 2026-12-15 | Through button placement, dimming past utterances, abolishing modes, and smooth scrolling, up to making GitHub the source of truth and writing the handoff procedure between AIs in AGENTS.md (57 utterances) |

## Origins and handling

- The four other than worldview and onion are based on ZIP files created by ChatGPT's PLATON skill
- The source of truth for the playback components is [takamitsu-ishioka/platon](https://github.com/takamitsu-ishioka/platon). All four were rebuilt on 2026-12-15 from their respective `replay.json` using the builder from the source of truth (commit 555ca4e). The data (`replay.json` and `replay_data.js`) is unchanged from the ZIP files; only the appearance and controls changed (modes abolished, past utterances dimmed, smooth scrolling, controls moved to the top). For protocol, the rebuilt result matched ChatGPT's ZIP byte for byte
- On the same day, all four were rebuilt once more with the source of truth (commit 5122600) that groups the control buttons into three clusters by type and turns them into icons. They were then rebuilt again with the source of truth (commit 8e8d94c) that splits the settings into two framed groups, "解説" (commentary) and "速度" (speed). The spacing inside the commentary group was then widened (commit 55aa2f6). At this time, the date of purpose_before_plan (originally "date unknown") was set to 2026-12-15, and the proviso in genesis saying "content review and permission are required before publication" was changed to "publication was checked and permitted by Kisaburo Yamada." Only these two places in `replay.json` were changed
- In genesis, Claude Code added commentary to the messages where readers without the context would stumble (1, 3, 4, 5 and 52) on 2026-12-15, at Kisaburo Yamada's decision. The added commentary is marked "（補足）" (supplement), so it can be told apart from the commentary written by ChatGPT. None was added to the remark about the current employer (message 39)
- On 2026-12-15, Kisaburo Yamada decided that the distribution terms are the same as JibunDev's (free to modify and redistribute, keeping the credit "作者: 山田喜三郎" (Author: 山田喜三郎)). The note in genesis saying "the formal distribution terms are undecided" was changed accordingly, and a supplement with the same content was added to message 72
- worldview is the ZIP produced by ChatGPT's skill (10 messages), which was rebuilt with the canonical builder (commit e17d39a) and confirmed to match byte for byte; Claude Code then appended 4 messages from the short follow-up session (for which ChatGPT output only `replay.json`) on 2026-12-15, at Kisaburo Yamada's decision. The commentary on the 4 appended messages is marked "（補足）" (supplement). The behind-the-scenes part of the short session (the exchange where the skill could not be invoked) was left out. The date format was aligned with the others, and "needs confirmation before publication" was changed to "permitted"
- onion was confirmed to match byte for byte when the ZIP created by ChatGPT's skill (with 8 figures) was rebuilt with the canonical builder that supports images (commit 63d2587). The figures are SVGs that ChatGPT redrew based on the figures in the conversation, not the original images themselves. At publication, "公開前の私的な草稿" (a private draft before publication) was changed to "許可した" (permitted), and Claude Code added "（補足）" (supplementary note) explanations to message 1 (a link to a deleted draft page) and message 21 (the meaning of DARP) (2026-12-15, Kisaburo Yamada's decision). Only this one is played back with the new engine that supports images
- The first prototype (memo) followed the same flow as the first half of genesis and used an old engine, so on 2026-12-15, at Kisaburo Yamada's discretion, it was taken down and deleted. It remains in the git history
- Kisaburo Yamada's utterances are the original text; ChatGPT's utterances are edited summaries. This is not a complete export of the conversations
- Kisaburo Yamada decided on publication on 2026-12-15 (wording such as "before publication" remaining in purpose_before_plan and elsewhere dates from when they were created)
