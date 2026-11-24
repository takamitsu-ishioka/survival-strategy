# survival-strategy — Strategy for Surviving

[日本語](README.md)  

## Purpose

To make sure that Yamada Kisaburo (real name: Ishioka Takamitsu) can keep making a living on their own after 2027-04.  
Line up the strategic objectives for that, and advance each in its own subdirectory. The aim is that it's fine whichever bears fruit first, and fine if all of them do.  

## Strategic Objectives

| # | Strategic objective | Means | Location |
|---|---|---|---|
| 1 | **Secure a source of income from 2027-04 onward** | Pursue a cyber handyman business (self-employment) and taking a post (employment / contract work) in parallel | [jobs/](jobs/) |
| 2 | **Earn money and honor repeatedly from something built once** | Publish an "executable philosophy" = Yamada Ghost, and observe the market's response | [yamada_ghost/](yamada_ghost/) |

- Objective 1 has a deadline (the current contract ends on 2027-03-31). Objective 2 has neither a numerical target nor a deadline, because it can't be predicted  
- Objective 2 supports objective 1. If the name becomes known, it could lead to handyman requests or offers of a post (conjecture)  
- Receiving money through objective 2 may affect receipt of employment insurance and the work rules of the current job. The order will be decided in line with [jobs/timeline.md](jobs/timeline.md)  

## Structure

```
jobs/                       Strategic objective 1. The former jobs repository (absorbed with its history)
  profile/career.md         SSoT: career history, skills, self-promotion
  benriya/                  Cyber handyman (self-employment)
  shikan/                   Taking a post (employment / contract work)
  timeline.md               Deadlines and steps (order of employment insurance and starting the business)
  sessions/                 Conversation logs with AI (Claude Code)
  tools/session_sanitize.sh Prepares conversation logs for publication
yamada_ghost/               Strategic objective 2
  concept.md                Concept (decided items and undecided items)
  sources/                  Primary sources for the concept (conversation logs with ChatGPT)
tools/
  chatgpt_share_export.sh   Extracts a conversation from a ChatGPT share link as Markdown
```

## Scope of Publication

**Planned to be public.** The repository itself will serve as a "giant self-introduction" (carrying over the policy of [jobs/README.md](jobs/README.md)).  
However, `jobs/shikan/applications.tsv` (application tracking) and `jobs/tools/_redaction_rules.tsv` (redaction rules) are kept outside git's control.  
It is managed as a separate repository from the home repository (home-ide-developer), which excludes it via `.gitignore`.
