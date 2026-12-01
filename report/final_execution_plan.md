# Day17 final execution plan

Student: Nguy?n Thanh Quang ? 2A202603083

| Rubric item | Current state | Output | Check | Remaining work / evidence |
|---|---|---|---|---|
| CARLA individual review (35) | Reviewed 30 RGB/overlay pairs; corrected factual claims | `report/carla_review.md` | Entry count, mask/box cross-check, image review | QA report records 30 entries and exact mask consistency |
| CARLA summary (15) | Summary and next-run matrix included | same | Check findings against reviewed images and S-01 | `report/carla_review_qa.md` |
| AI images (15) | No actual images yet; image tool refused generation; local SD install was interrupted due 2.6GB wheel | notebook | Colab GPU generation, open-image and visual review | Run notebook on Colab T4, curate outputs |
| Boxes (25) | Cannot truthfully annotate absent images | `ai_images/boxes.xml` | Official `label_ai.py`, parse and inspect every box | Label curated images using official UI and export XML |
| AI report (10) | Prior report states BLOCKED and contains planned prompts | `report/ai_images.md` | Compare claims to manifest, files, XML | Update after actual generation and annotation |

Current environment: Python 3.12.10 and required base packages available; RTX 3050 Ti 4GB visible, but torch/diffusers were absent. PyTorch wheel download was stopped before install. No commit or push.
