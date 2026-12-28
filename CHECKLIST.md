# Checklist

Tick each box (change `[ ]` to `[x]`) only when it is true. The last box comes last.

## Plan and data

- [x] `plan.md` was filled in before the analysis started.
- [x] Every data source is recorded in `data/README.md` with its link, licence and date accessed.
- [x] No file over 50 MB is committed; large data are fetched by `scripts/get_data.py`.
- [x] The project holds no personal data and no passwords, API keys or tokens.

## Code

- [x] A fresh copy reruns the whole analysis with the one command in the report.
- [x] Every random seed is fixed, and the test set (if any) was used once, at the end.
- [x] Any function I wrote for reuse has at least one test with an answer I worked out myself.

## Figures and report

- [x] At least three figures, each with labelled axes, units and readable text, saved in `figures/`.
- [x] Every figure in `figures/` is shown and discussed in `report.md`.
- [x] Every number in the report comes from code I ran, and sits next to a baseline.
- [x] The report states its limitations and does not read correlation as cause.
- [x] The AI use section says which tools I used, what for and how I checked the output (or that I used none).
- [x] I reviewed my work against `RUBRIC.md` and improved the weakest area.
- [x] `python tests/check_results.py` passes on my computer.

## Share

- [ ] Ready to share
