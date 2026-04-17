# Editorial Workflow Status

## workflow_preflight
- Selected stages: inventory, template_diff, course_sync, phase3_review, review_triage, rewrite_backlog
- Analysis mode: heuristic_preflight
- Phase 0 ready: yes
- Template unification status: analysis_only
- House style confirmation status: draft_not_human_confirmed
- Rewrite production gate open: no
- Notes:
  - Phase 0 readiness is enforced before the editorial workflow runs.
  - The current workflow produces analysis and planning artifacts only; rewrite-production remains separately gated.
  - Rewrite production gate is closed until template unification is confirmed and house style is human-confirmed.
- Blocking issues:
  - None

## inventory
- Return code: 0
- Duration seconds: 2.546
- Artifacts:
  - reports/inventory_pipeline_report.md
  - outputs/inventory/summary.json
  - outputs/style_extraction
  - extracted_assets/outlines
  - extracted_assets/notation
  - extracted_assets/style_samples
  - extracted_assets/anti_patterns

## template_diff
- Return code: 0
- Duration seconds: 0.492
- Artifacts:
  - reports/template_diff_report.md
  - outputs/template_diff/template_diff.json

## course_sync
- Return code: 0
- Duration seconds: 0.828
- Artifacts:
  - reports/course_sync_report.md
  - outputs/course_sync/summary.json

## phase3_review
- Return code: 0
- Duration seconds: 9.341
- Artifacts:
  - reports/phase3_review_report.md
  - outputs/reviews/summary.json

## review_triage
- Return code: 0
- Duration seconds: 0.264
- Artifacts:
  - reports/review_triage_report.md
  - outputs/review_triage/summary.json

## rewrite_backlog
- Return code: 0
- Duration seconds: 0.267
- Artifacts:
  - reports/rewrite_backlog_report.md
  - outputs/rewrite_backlog/summary.json
