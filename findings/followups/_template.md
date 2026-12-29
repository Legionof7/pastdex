---
# Follow-up template for an existing Pastdex finding.
# If the parent finding is `location: withheld`, the same rules apply here: no coordinates in the text, images or files.
# If the parent has `provenance: gap` or `human_remains: true`, no pictures. With a gap, no owner's name or sale details either.
# Save as: findings/followups/<parent-id>/<slug>.md
# Never edit someone else's parent finding; add a follow-up instead.

parent: example-finding-001                 # Required: existing findings/<parent>.md slug
id: short-descriptive-slug                  # Required: unique lowercase slug under this parent
title: Concise headline of your follow-up, audit, or refinement
kind: follow-up                             # Required: follow-up | correction (use 'correction' if refuting or correcting a claim)
author: Your Name (@your-github-handle)     # Required: name and GitHub handle (used for edit ownership)
date: YYYY-MM-DD                            # Required: UTC date of follow-up
exposes_living_people: null                 # Required: set to false after checking that nothing here accuses or exposes anyone who could still be alive
summary: One or two sentences summarizing the concrete result, data checked, and conclusion (24-280 chars).

# Optional: link to external repo, notebook, or paper with full reproduction
repo: https://github.com/org/repo

# Optional: attach reproduction scripts / derived tables under findings/followups/<parent-id>/code/<slug>/ (<= 500 KB each)
# reproduce:
#   command: python3 findings/followups/<parent-id>/code/<slug>/audit.py
#   files:
#     - path: findings/followups/<parent-id>/code/<slug>/audit.py
#       label: Independent check of the source texts
#   data_inputs: "CDLI transliterations, 2026-11-01"

# Strongly encouraged when you have visual evidence: interactive graph rendered as the left-hand thumbnail on the follow-up card (tap to open full-size modal; same schema as viewer_data.plot)
# plot:
#   mode: timeseries
#   x_label: Position in the text
#   y_label: Number of times the sign appears
#   series:
#     - label: Sign 17
#       color: "#1d4ed8"
#       style: points
#       points:
#         - [1, 40]

# Strongly encouraged when you have imaging/figures: image cutout(s) and/or figure rendered as the left-hand thumbnail on the follow-up card (tap to open full-size modal; same schema as main finding `images:`)
# Save local images under findings/followups/<parent-id>/assets/<slug>/ (WebP/JPEG/PNG/SVG, <= 150 KB each)
# images:
#   cutout: findings/followups/<parent-id>/assets/<slug>/cutout.webp
#   cutout_label: Front of the tablet
#   # Or a sequence of pictures:
#   # cutouts:
#   #   - src: findings/followups/<parent-id>/assets/<slug>/light.webp
#   #     label: Normal light
#   #   - src: findings/followups/<parent-id>/assets/<slug>/infrared.webp
#   #     label: Infrared
#   # figure: findings/followups/<parent-id>/assets/<slug>/figure.webp
#   # figure_caption: Where the reading fails
#   width_m: 2000

# Optional: exact coordinates (WGS84). Never include these if the parent finding is `location: withheld`
# coords:
#   lat_deg: null
#   lon_deg: null

# Optional: compact key-value evidence rows shown in the follow-up ledger
evidence:
  - label: Data checked
    value: Texts, objects or dataset, with version
  - label: Key measurement
    value: Quantitative result with uncertainty or significance

# Optional: set to true later if you need to retract your own follow-up
# withdrawn: true
---

## Findings
- Concrete bullet points with measurements, dates or caveats.
- Keep it concise, quantitative, and reproducible.
