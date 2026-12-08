# PLP Data Analytics Capstone (Track A: Retail & E-Commerce) — Duka Electronics

## Business Problem
Duka Electronics operates multi-branch retail and omnichannel sales across Kenya, handling thousands of orders across branches, customer segments, sales channels, and product lines. Raw transaction and customer records contain formatting inconsistencies, missing or imputed prices, outlier values, and unlinked walk-in/unregistered orders that limit leadership visibility into revenue drivers and operational performance.

This project builds a reproducible data cleaning, SQL querying, exploratory data analysis (EDA), and interactive dashboarding pipeline to answer key commercial questions:
- How does gross revenue and order volume trend over time?
- Which branches, sales channels, customer segments, and products generate the highest revenue and average order value (AOV)?
- How can leadership use a live dashboard and stakeholder summary to guide branch allocation, promotions, and channel strategy?

## Key Findings
- **Scale & Revenue:** Across **6,200** orders in the cleaned analytics dataset ([`data/looker_studio_duka_orders.csv`](data/looker_studio_duka_orders.csv)), gross revenue totals **KES 302,424,200** with an average order value (AOV) of approximately **KES 48,778**.
- **Branch Concentration:** **Nairobi** leads branch revenue (**KES 102,220,300**), followed by **Mombasa** (**KES 44,488,700**) and **Kiambu** (**KES 42,788,500**), while regional branches (`Nakuru`, `Uasin Gishu`, `Kilifi`, `Kisumu`) represent substantial growth opportunities.
- **Channel Mix:** **In-Store** is the largest revenue channel (**KES 157,537,300** standardized / **KES 157,428,300** prior to casing merge), followed by **Online** (**KES 111,648,200**) and **Phone order** (**KES 33,238,700**).
- **Customer Segments:** **Consumer** accounts for the largest share of revenue (**KES 182,884,000**), followed by **SME / Office** (**KES 78,613,900**) and **Campus / Creator** (**KES 40,697,800**), with **Unregistered** orders cleanly flagged rather than dropped.
- **Data Quality & Governance:** Automated cleaning flags imputed prices (`price_imputed`) and extreme values (`is_outlier`), standardizes dates and categories, and preserves customer privacy through pseudonymised IDs and aggregate reporting.

## Tools
- **Programming & Data Analysis:** Python (`pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `openpyxl`, `reportlab`), Jupyter Notebooks / Google Colab
- **Querying:** SQL ([`sql/queries.sql`](sql/queries.sql))
- **BI & Visualization:** Google Looker Studio, Google Sheets, Microsoft Excel
- **Version Control & Environment:** Git, GitHub, PowerShell, VS Code

## Repository Structure
```text
plp-capstone-a-sheril-kerubo-nyabuto/
├── README.md
├── requirements.txt
├── data/
│   ├── README.md
│   ├── generate_capstone_data.py
│   ├── customers.csv
│   ├── orders_raw.csv
│   └── looker_studio_duka_orders.csv
├── src/
│   └── cleaning.py
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
├── sql/
│   └── queries.sql
└── reports/
    ├── executive_summary.md
    ├── executive_summary.pdf
    ├── visual_report.pdf
    ├── slides.pdf
    ├── stakeholder_summary.xlsx
    └── looker_studio_dashboard.png
```

## How to Run
1. **Clone the repository and open it in PowerShell:**
   ```powershell
   git clone [https://github.com/sherilkerubo/plp-capstone-a-sheril-kerubo-nyabuto.git](https://github.com/sherilkerubo/plp-capstone-a-sheril-kerubo-nyabuto.git)
   cd plp-capstone-a-sheril-kerubo-nyabuto
   ```
2. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
3. **Generate synthetic capstone data (if regenerating from scratch):**
   ```powershell
   python data/generate_capstone_data.py
   ```
4. **Run the cleaning pipeline, notebooks, and SQL queries:**
   - Execute [`src/cleaning.py`](src/cleaning.py) or open [`notebooks/01_cleaning.ipynb`](notebooks/01_cleaning.ipynb), [`notebooks/02_eda.ipynb`](notebooks/02_eda.ipynb), and [`notebooks/03_analysis.ipynb`](notebooks/03_analysis.ipynb) in Jupyter / VS Code.
   - Run the analytical queries in [`sql/queries.sql`](sql/queries.sql) against your SQL engine/database.
5. **View reports and dashboard:**
   - Open [Executive Summary (PDF)](reports/executive_summary.pdf), [Executive Summary (Markdown)](reports/executive_summary.md), [Visual Report (PDF)](reports/visual_report.pdf), [Presentation Slides (PDF)](reports/slides.pdf), or [Stakeholder Summary (Excel)](reports/stakeholder_summary.xlsx).
   - Open the live Looker Studio report using the link below or view the [Dashboard Layout Preview](reports/looker_studio_dashboard.png).

## Dashboard & Report Links
- **Live Looker Studio Dashboard:** [Open Interactive Looker Studio Report] https://datastudio.google.com/reporting/e42a1fe0-c95d-427d-9640-ab764b361c76
- **Dashboard Layout Preview:** [Dashboard Layout Preview (PNG)](reports/looker_studio_dashboard.png)
- **Executive Summary:** [Executive Summary (PDF)](reports/executive_summary.pdf) | [Executive Summary (Markdown)](reports/executive_summary.md)
- **Visual Report:** [Visual Report (PDF)](reports/visual_report.pdf)
- **Presentation Slides:** [Demo Day Slides (PDF)](reports/slides.pdf)
- **Stakeholder Summary Workbook:** [Stakeholder Summary (Excel)](reports/stakeholder_summary.xlsx)

## Author Details
- **Name:** Sheril Kerubo Nyabuto
- **Program:** Power Learn Project (PLP) — Data Analytics Capstone (Track A: Retail & E-Commerce)
- **GitHub:** [https://github.com/sherilkerubo](https://github.com/sherilkerubo)
- **Repository:** [https://github.com/sherilkerubo/plp-capstone-a-sheril-kerubo-nyabuto](https://github.com/sherilkerubo/plp-capstone-a-sheril-kerubo-nyabuto)