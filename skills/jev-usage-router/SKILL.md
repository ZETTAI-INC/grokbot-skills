---
name: jev-usage-router
description: >-
  Use this only before a one-off heavy step: large browser/GUI research, a deep
  scrape, a costly retry, or spawning/creating an extra bot. Never for standing
  routines or repeated light checks. In active mode, honor its action.
---
# Jev usage router (shadow / active)

Cheap TypeSafe **Jev** decision before expensive, non-routine Grok Bot work.
Lab: `<WORKDIR>/jev-lab` on the agent computer.

## Config (`<WORKDIR>/jev-lab/config.json`)

- `mode`: `shadow` (default) or `active`
- `enabled`: true/false
- `kill_switch`: true bypasses Jev
- `confidence_threshold`: default 0.85

Shadow = call Jev if key present, **log only**, do not change execution.
Active = honor `action` when confidence >= threshold; else escalate.
Kill = `kill_switch: true` or `enabled: false`.

## When to call

Call only before a one-off heavy step:
- large browser/GUI research across many pages or sites
- deep scrapes (e.g. big Apify runs)
- retrying an expensive step that already failed
- spawning or creating an extra bot

Never call:
- inside a standing routine or any scheduled/repeated run (session keep-alive, LINE WORKS checks, QR refresh, morning/night checks, digests). The routine prompt already decided the work; just do it.
- for light browser steps (open one page, check login, light scroll)
- for trivial replies, calendar reads, or human-approved sends/deletes/payments

## How to call

```bash
cd <WORKDIR>/jev-lab
.venv/bin/python router.py \
  --goal "<one-line goal>" \
  --context "<known context>" \
  --planned "<expensive step>"
```

Needs `TYPESAFE_API_KEY` in the environment. Never paste keys into chat or files.
Stdout JSON: `action` (`proceed`|`simplify`|`skip`|`escalate`), `honor`, log under `logs/`.

## Honor rules

- Shadow: keep original plan; optionally mention Jev suggestion.
- Active + honor: follow `proceed` / `simplify` / `skip` / `escalate`.
- Send/delete/pay still need explicit human approval.

## Smoke check

```bash
cd <WORKDIR>/jev-lab && .venv/bin/python router.py --goal smoke --planned "browser research"
```

If error is key missing, load the key into env then rerun.
