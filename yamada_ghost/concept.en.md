# Yamada Ghost — Concept (as of 2026-11-24)

Source: [sources/2026-11-24_chatgpt_share_log.md](sources/2026-11-24_chatgpt_share_log.md) (a conversation with ChatGPT, extracted with `tools/chatgpt_share_export.sh`).  
The conversation changes direction many times, so this summary **gives priority to what was decided last**.  
Where the "Decided by" column says ChatGPT, it means only that the person did not object to ChatGPT's proposal. They did not state it themselves.  

## In a Nutshell

**Sell a philosophy that can be executed.** The content is Kisaburo Yamada's working environment itself (CLAUDE.md, tools, initialize.sh).  
It is not an AI that explains philosophy, but an AI that works according to a philosophy. What is sold is not the philosophy but **the results the philosophy produces**.  

## Aims (Why Do This)

- "Make money without toil" means increasing the production of value without increasing labor. Earning income repeatedly from something made once  
- Set no numerical targets, because they can't be predicted. **Publish first, then observe the market's reaction**  
- Even with little money, honor remains. Honor (the state in which others trust one's abilities and results) turns into money in the form of requests for advisory work, lectures, writing, and development  
- Do not fear being imitated. The more people imitate, the more independent implementations and verifications there are (DJC), and through credits the original author's name spreads  

## Confirmed Decisions

| Item | Content | Decided by | Time |
|---|---|---|---|
| Numerical targets | Set none (because they can't be predicted) | The person | 05:23 |
| Product | "A philosophy that can be executed" | The person | 05:32 |
| Spread policy | Don't fear being imitated. Fear not being imitated | The person | 05:34 |
| Terms of use | CLAUDE.md may be freely modified and redistributed. Credit is required, however | The person | 05:37 |
| Name and content | Yamada Ghost. The content is the current working environment itself. The source is in git | The person | 05:56 |
| Price | Paid, but after the fact, with no deadline | The person | 05:56 |
| Target environment | Claude Code only for the time being | The person | 05:59 |
| Demo site | Will not build one. It costs too much money and effort. The product itself can be cloned and tried | The person | 06:14 |
| Purpose of the product | Solving the user's problems. So the user must be able to use it well | The person | 06:21 |
| Git concepts | Operations may be done on the user's behalf, but the concepts must be understood (it's a problem if "Shall I commit?" gets "???") | The person | 06:21 |
| Customer | A person who can **ask** "What is a commit?" Someone who asks about what they don't understand and tries to resolve it themselves | The person | 06:34 |
| Manual | A manual is needed covering "what git is" and basic usage | The person | 06:48 |

## Proposals from ChatGPT That Look Usable (Undecided)

- License: documents under **CC BY 4.0** (attribution of the author, indication of the license, and a statement that changes were made). Code under a separate license such as MIT  
  - Prevent modified versions from being mistaken as approved by the original author  
- Handling of deferred payment: at first, make it **optional** (close to a tip or donation), and state that clearly  
- Page for accepting payments: GitHub Pages cannot be used for sites whose main purpose is commercial transactions, so prepare a separate one  
- Advertising: do not use paid advertising (with Google Ads in the past, clicks cost money and did not lead to contracts)  
  1. Get found on GitHub (README, Topics, Discussions)  
  2. Write articles on note and X that **put the execution results of ordinary Claude Code and Yamada Ghost side by side** (Don't Judge. Compare.)  
  3. Let the people who imitate it spread the word (credit and a link to the original remain)  
  - Copy ideas: "Don't make the AI do the work. Make it doubt the work itself." "Escape from the jungle of objects."  
- Target English-speaking audiences too (build the Japanese and English versions from the same repository)  
- Design principle: **Do the operations on the user's behalf. Do not make the judgments for them. Provide the knowledge needed for judgment**  
- Boundary of knowledge: knowledge used inside problem solving (e.g., "don't bundle") need not be known by the user. Knowledge for the user to choose or permit (e.g., commit) must be understood  
- Final form: not bringing the user closer to Kisaburo Yamada, but, as they keep using it, growing into **the user's own Ghost**. "Use my world model. But do not trust my world model."  
- Division: Yamada Ghost Core (the philosophy; independent of AI) and Yamada Ghost for Claude Code (the execution environment). At first, only the Claude Code version  
- Observe where people who stumble during setup stumble (git, the CLI, the Claude contract, the idea of an AI agent)  

## Withdrawn Items

- Demo site (06:14): considered a browser-accessible terminal (ttyd) plus disposable containers or VMs, but dropped it because it adds responsibilities the real product doesn't have: server administration, security, Claude usage fees, and concurrent connections  
- ChatGPT's proposal (06:21) to "not make people who can't use git aware of git": the product's purpose is the user's own problem solving, so understanding the concepts can't be skipped  

## Shape of the Distributed Repository (ChatGPT's Proposal)

```text
yamada-ghost/
├── CLAUDE.md
├── README.md        Purpose, setup method, usage examples, terms of use, where to pay
├── LICENSE
├── initialize.sh
└── docs/
    └── git.md       An introduction to git for using Yamada Ghost (what git is / repository / clone / commit / diff / branch / push・pull / working with Claude Code)
```

- A sentence to put at the start of the manual: "If there is anything you don't understand, ask Claude before you act. If you don't know how to ask, it's fine to just say 'I don't understand.'"  
- Separate general git concepts from Yamada Ghost's own operating rules  
- The manual serves not only for humans to read but also as reference material for Claude to use when explaining to the user (the same knowledge is not managed twice)  

## Related

- `~/ghost` (an existing repository on this machine, outside this repository): A concept and implementation for turning people, AI, knowledge, and work sessions into a "Ghost" that can be called over the LAN. The name is the same, but the relationship with Yamada Ghost (whether they are the same thing, a component, or separate) is **not recorded. Needs confirmation with the person**  
- [jobs/benriya/](../jobs/benriya/) (Cyber Handyman): "Philosophy advisor," "fees arise once the trouble is resolved." If Yamada Ghost makes the name known, it may lead to requests to the handyman service (speculation)  

## Open Items

- [ ] The scope and method for removing personal information, confidential information, and credentials from the working environment to be published  
- [ ] The name and location (GitHub) of the distributed repository  
- [ ] License (is CC BY 4.0 + MIT fine?)  
- [ ] How to receive deferred payment (optional tips, or deferred payment with an obligation to pay)  
- [ ] Write the git introduction manual (docs/git.md)  
- [ ] The subject of the first comparison article (giving the same request to ordinary Claude Code and Yamada Ghost)  
- [ ] **When to start receiving money, and its relationship to employment insurance (the benefit for elderly job seekers) and the current employer's work rules** (see [jobs/timeline.md](../jobs/timeline.md)). Free publication alone seems unlikely to be a problem, but this is speculation. Confirm at Hello Work
