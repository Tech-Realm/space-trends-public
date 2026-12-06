# Evidence: finetuning-platforms-watch

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check finetuning-platforms-watch`.

## Checks

```yaml
checks:
  - name: rows-sourced-and-fresh
    run: "python3 $LP_PACK_DIR/code/watch_check.py $LP_PACK_DIR/code/platforms.md --max-age 45"
    expect_regex: "^[1-9]\\d* rows ok"
  - name: stale-row-caught
    description: "the same table 90 days later must fail"
    run: "python3 $LP_PACK_DIR/code/watch_check.py $LP_PACK_DIR/code/platforms.md --max-age 45 --today 2027-03-04"
    expect_exit: 1
rubric:
  - "Output matches spec/SPEC.md Goal."
```

## Version 0.1.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:11 | read-and-verify | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:02:12 | read-and-verify | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:02:12 | read-and-verify | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:02:12 | read-and-verify | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:19:09 | read-and-verify | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:19:09 | read-and-verify | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:19:09 | read-and-verify | default | darwin-a8f040c2 | PASS | 0.08 |

