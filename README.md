# GRC Portfolio

My GRC project. I built the main ISMS (ISO 27001) and business continuity
documents for my own university, Saarland University. The public facts are
real and sourced from the internet; the risks, scores, owners and dates are made up.

## Folders

| Folder | What is in it |
| --- | --- |
| `risk-register/` | 18 risks with scores, owners, controls and fixes |
| `soa/` | Statement of Applicability, all 93 Annex A controls |
| `bcm/` | BIA, continuity plan and tabletop exercise for exam registration |
| `dashboard/` | Risk dashboard and KPI/KRI page |
| `powerbi/` | The dashboard in Power BI |
| `evidence/` | Public data behind the likelihood scores |
| `grundschutz/` | Risks mapped to BSI IT-Grundschutz |

## What it looks like

The risk dashboard lists every risk, worst first. You can search it, pick a
rating or show only overdue fixes. All scores and dates are made up.

![Risk dashboard with totals, filters and the risk table](docs/risk-dashboard.svg)

The KPI and KRI page marks each indicator OK or ACTION against its target.

![KPI and KRI dashboard](docs/kpi-kri.svg)

To use the filters, download the repo and open
`dashboard/output/risk-dashboard.html` in a browser.

## Run

```bash
pip install openpyxl matplotlib
python3 risk-register/build_register.py
python3 soa/build_soa.py
python3 bcm/build_bia.py
python3 dashboard/risk_dashboard.py
python3 dashboard/kpi_kri.py
python3 grundschutz/control_status.py
cd evidence && python3 kev_refresh.py
```

Start with the register; the other scripts read from it.
