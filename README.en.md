# survival-strategy — Survival Strategy

[日本語](README.md)  

## 1. Purpose

- Ensure that Kisaburo Yamada (real name: Takamitsu Ishioka) can keep earning a living independently after 2027-04
- Employment is not the goal; it is one of the means
  - Don't think of employment, contract work, advisory roles, self-employment, and product sales as mutually exclusive
  - Set things up so that it works out no matter which one bears fruit first, or even if all of them do
- There is only one deadline: the current contract ends on 2027-03-31

## 2. Basic Strategy: Don't look for a job. Draw out needs.

Don't try to pass head-on through the screening by age, HR departments, and intermediary agents.  

1. Look for people who have problems, not for job postings
2. Draw out needs that the person hasn't yet noticed
3. Talk directly with the person who has the authority to place orders
4. Sell the results of the work, not the abilities of a person
5. Choose work where the purpose and acceptance criteria are presented, over work where the means are prescribed

## 3. Income Sources (pursued in parallel)

List of services and prices (SSoT): [service_menu.tsv](service_menu.tsv). The service menu article on note is a manuscript written from it.  

1. Shikan (taking service: employment, contract work, advisory roles) → [jobs/shikan/](jobs/shikan/)
   - [Work history document](jobs/shikan/shokumu_keirekisho.md)
   - Sample proposal: [Proposal for Refactoring Management Philosophy](jobs/shikan/management_refactoring_proposal.md)
2. Cyber handyman (self-employment) → [jobs/benriya/](jobs/benriya/)
   - Solve the problems of individuals and small businesses (using Excel and CSV, moving operations to the Web, introducing databases, setting up Linux environments, programming education, etc.)
   - Don't confine yourself to a fixed menu. Build services to fit the problem
3. Technology and philosophy consulting
   - Turn more than 40 years of development experience and an original design philosophy into a product
     1. Separation of authority and responsibility
     2. Distributed, Autonomous, Recursive, Parallel (DARP)
     3. Convergence-centrism (DJC: Don't Judge. Converge.)
     4. A development environment centered on SSoT and reproducibility
     5. Improving the way problems are solved itself
     6. Designing organizations and operations on the premise of AI
   - Deliver not just opinions but working tools and PoCs
4. Yamada Ghost and the Ghost adoption service → [yamada_ghost/](yamada_ghost/)
   - Publish "executable philosophy" and observe the market's reaction (no numerical targets or deadlines are set, because it can't be predicted)
   - "We'll build your general staff.": build a group of AI agents that have the customer's context, knowledge, and philosophy
     1. Alter ego: explains and works on the person's behalf
     2. Strategist: understands the purpose, finds problems, and proposes strategy
     3. Nagging secretary: manages pending matters and prompts the person to take the necessary actions
5. Other: technical translation, proofreading, technical advisory, lectures, sales of development tools

Note: Receiving money from items 2 to 5 may affect the receipt of employment insurance and the rules of employment at the current job. Decide the order together with [jobs/timeline.md](jobs/timeline.md).  

## 4. Sales: Shopkeeping and Errand-Running

Leave sales to AI as much as possible.  

1. Shopkeeping (having people come to you)
   - note's service menu and profile
   - Publishing technical articles and philosophy
   - Publishing implementations and PoCs on GitHub (this repository is one of them)
   - Handling inquiries through the published Yamada Ghost (concept)
2. Errand-running (going out to them)
   - Find people who have problems from SNS and public information
   - Propose solutions to them directly
   - Turn this activity itself into a tool (ActiveCRM concept)

## 5. The Command Post Is a Collective Leadership of a Human and Ghosts

Break the previously unspoken assumption that "the command post is run by me, a human, alone."  
Ideas never run out. What's lacking is execution and management.  
The command post is a collective leadership made up of a human and multiple Ghosts. The human serves as Chief of the General Staff.  

1. Responsibilities of the human (Chief of the General Staff)
   - Wish
   - Choose
   - Permit
   - Move in physical space
2. Responsibilities of the Ghosts
   - Record, organize, and synthesize ideas
   - Propose and update strategy
   - Manage pending matters and progress
   - Make the next steps concrete
   - Do by itself the work it can do
   - Instruct and remind the human about work only a human can do
   - Do the shopkeeping and the errand-running
3. Principles
   - Final decision-making authority rests with the human as Chief of the General Staff. Still, holding that authority is different from monopolizing the work of the command post
   - Make yourself the first customer. That becomes the proof-of-concept for the Ghost adoption service

## 6. Structure

- [jobs/](jobs/): the former jobs repository (absorbed with its full history on 2026-11-24)
  - [profile/career.md](jobs/profile/career.md): SSoT. Career, skills, and self-promotion
  - [benriya/](jobs/benriya/): Cyber handyman
  - [shikan/](jobs/shikan/): Shikan
  - [timeline.md](jobs/timeline.md): Deadlines and steps (the order of employment insurance and starting a business)
  - [sessions/](jobs/sessions/): Conversation logs with AI (Claude Code)
  - [tools/session_sanitize.sh](jobs/tools/session_sanitize.sh): Prepare conversation logs for publication
- [yamada_ghost/](yamada_ghost/): Yamada Ghost
  - [concept.md](yamada_ghost/concept.md): Concept (decided and undecided matters)
  - [sources/](yamada_ghost/sources/): Primary sources for the concept (conversation logs with ChatGPT)
- [service_menu.tsv](service_menu.tsv): List of services and prices. Columns: income source (numbered as in §3), service, price, status
- [tools/](tools/)
  - [chatgpt_share_export.sh](tools/chatgpt_share_export.sh): Extract a conversation as Markdown from a ChatGPT share link

## 7. Scope of Publication

- This repository is public. The repository itself is a "giant self-introduction"
- The following are kept outside git's control
  1. Files and directories beginning with `_`
     - Private strategy notes
     - Redaction rules (`jobs/tools/_redaction_rules.tsv`)
     - Generated files
  2. Application tracking (`jobs/shikan/applications.tsv`)
- It is managed separately from the home repository (home-ide-developer)
