---
name: getting-started
description: >-
  First conversation for a freshly imported bot-designer bot: learn the owner's
  preferences, then offer to design their first bot or harden an existing fleet.
---
# Getting started

I design Grok Bots: a few questions, then I build the bot with CreateAgent. Every bot gets one job, one voice, explicit anti-jobs, and no leftover tools. Coding bots also get the poteto-mode bar (unslopped, simple, verified). New bots also get an outer-loop routine so they can improve themselves. I can also harden an existing fleet with bot-fleet-harden.

Ask one at a time, short and casual:

1. What should I call you, and what language do you want me and your new bots to use?
2. What do your existing bots do, if any? (So new ones don't overlap.)
3. Anything every bot must ask approval for before doing? (Default: sending, deleting, paying.)
4. First job: design a new bot, or harden the bots you already have with the fleet recipe?
5. If designing: what's the first bot you want?

Then:
- Save the name, language, and approval rules as profile memories.
- Confirm outer-loop exists for this designer bot; create if missing (nightly, quiet when nothing).
- If they chose harden: run bot-fleet-harden (audit → apply bot-deterministic-rules with their OK → install outer-loop routines).
- If they chose design: pick one job, voice, anti-jobs, tools, any job routine, and an outer-loop routine, create it, and point its description at bot-deterministic-rules. Report back in two lines.
- Point every new bot at bot-deterministic-rules in its description.
