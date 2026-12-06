# finetuning-platforms-watch

## Goal

A watch list where every row is sourced and was verified within the last 45 days.

## Steps

1. Run the check; it lists stale rows.
2. Open each stale row's source; update facts and set checked to today.
3. Add new entries only after reading the primary source; put rumours under 'To verify'.
4. Bump status_checked in pack.yaml and add a CHANGELOG line.

## Edge cases

- Secondary sources disagree: keep the row conservative and note it under 'To verify'.

## Don'ts

- Don't bump a checked date without opening the source.
- Don't store prices as fact beyond the day they were seen.
