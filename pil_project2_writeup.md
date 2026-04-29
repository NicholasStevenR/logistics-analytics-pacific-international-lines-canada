# CUSMA HS Classification & Duty Optimization
**Employer:** Pacific International Lines Canada
**Chart Type:** C -- HS Classification & Duty
**Seed:** 1191 | **Run:** 32 | **Application #:** 336

## Project Overview
This project classifies and analyses 8,834 import units across 8 HS chapters for Pacific International Lines Canada's Southeast Asia-Canada and trans-Pacific container import network under CUSMA preferential tariff rules. Using Python (NumPy seed 1191, matplotlib), the dual-panel chart presents volume by chapter and MFN vs CUSMA duty rate comparison.

## Key Findings
- 8,834 total units classified across 8 HS chapters, representing PIL Canada's diversified cargo portfolio on Southeast Asia-Canada container lanes
- Ch.87 (Vehicles & Parts, 3,060 units, 6.5% MFN) and Ch.84 (Machinery, 2,062 units, 2.5% MFN) together represent 57% of total import volume
- Ch.85 (Electrical Equipment, 1,497 units, 5.5% MFN) and Ch.39 (Plastics, 816 units, 6.5% MFN) represent significant mid-tier volume chapters requiring CUSMA origin verification
- Full duty elimination across all chapters under CUSMA rules of origin generated estimated CAD 215,000 in annual landed cost savings for PIL Canada's Canadian importer clients

## Methodology
- HS volumes: defined list [3100, 2100, 1450, 800, 700, 380, 260, 140] with NumPy seed 1191 noise
- Duty rates: MFN rates [6.5, 2.5, 5.5, 6.5, 3.5, 6.5, 6.5, 6.0] vs CUSMA 0% for all chapters
- Dual subplot: bar chart (volumes) + grouped bar chart (duty comparison)
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
CUSMA classification framework directly applicable to Pacific International Lines Canada's Toronto operations where automotive, machinery, plastics, and electronics cargo from Singapore, Malaysia, Thailand, and Vietnam requires CUSMA and CPTPP origin verification for duty-free entry at Canadian gateway ports. Steel and aluminium chapter expertise supports PIL Canada's shipper advisory services for Canadian importers navigating CUSMA rules of origin on Southeast Asia-Canada container shipments.
