# homelab-health

Claude skill for checking how the caboose-ai homelab is doing. It reads the
caboose MCP (dash, systemd services, Prometheus, Loki, Paperclip and the org
brain) without changing anything, sorts what it finds into Down, Needs
attention and Info, and publishes one Claude artifact page titled
**Homelab health** that opens with a one-line verdict.

## Install

```bash
npx skills add caboose-ai/ai-skills@homelab-health -g
```

The skill needs the caboose MCP connected, and a Claude surface that can
publish artifact pages for the report.

## Use When

- You ask how the homelab is doing, or for a homelab health check.
- A scheduled workday run updates the report page.
- Something looks off on dash and you want one view of apps, services,
  metrics and logs together.

## Notes

- Read-only: it never calls `box_sync`, `caboose_deploy`, `box_action` or
  `discord_send_message`, and never asks `box_status` to refresh.
- The thresholds, PromQL checks, log query and known noise are in
  [SKILL.md](SKILL.md). Change them there when the box changes.
- Every run builds the page from the same template, so it always looks the
  same: [references/report-template.html](references/report-template.html)
  takes one JSON file of results, and
  [scripts/fill_report.py](scripts/fill_report.py) checks that file and writes
  it into the template (Python 3, standard library only).
- `logs_query` answers are cut at about 32 KB, so the skill re-runs the log
  query with known patterns excluded until nothing is hidden.
- A scheduled run updates the page every time but only posts when something
  is down or a new item needs attention since the last page.
