# Data Analyst Job Market in Poland – Analysis of Job Offers

AAn end-to-end analysis of 40 data analyst job offers collected in December 2026 from justjoin.it, pracuj.pl, rocketjobs.pl and LinkedIn: data collection in Python, cleaning in pandas, analysis in Excel and an interactive dashboard in Power BI.

![Dashboard – overview](images/przeglad.png)

## Business questions
1. Which skills do employers ask for most often?
2. How do salaries change with seniority (Intern → Senior)?
3. Which cities have the most offers, and how common is remote work?
4. Does the contract type (B2B vs employment contract) depend on seniority and affect pay?

## Tools
- **Python** – a simple script to record offers into CSV
- **pandas** – data cleaning and feature engineering
- **Excel** – pivot tables, XLOOKUP, COUNTIF, charts
- **Power BI** – data model, DAX measures, 2-page interactive dashboard

## Process

### 1. Data collection
Offers were collected manually from justjoin.it with a Python `input()` script that saves each offer to `data/oferty.csv` (city, company, work mode, salary and its type, seniority, required skills, contract type).

### 2. Data cleaning (pandas) – `src/main.py`
Raw data stays untouched; all fixes are done in code, so they are documented and repeatable.
- fixed typos in cities and company names (e.g. "Warszwa" → "Warszawa")
- fixed a wrong thousands separator in one salary (15.166 → 15166)
- unified text formatting (seniority levels, whitespace)
- converted all salaries (hourly / daily / monthly) to a **monthly salary** and an **hourly rate**, taking part-time jobs into account:
  - monthly = rate × 168 h (or × 21 days) × FTE
  - hourly = monthly ÷ (168 × FTE)
- exported the clean dataset to `data/oferty_czyste.xlsx`

### 3. Excel analysis – `data/oferty_czyste.xlsx`
- lookup tables (city → voivodeship, level → sort order) joined with **XLOOKUP**
- pivot tables: average salary by level, offers by voivodeship, work mode share
- skills table with **COUNTIF** and a bar chart

![Excel analysis](images/excel.png)

### 4. Power BI dashboard – `dashboard/Przeglad_Ofert.pbix`
- DAX measures: offer count, median salary, % of offers requiring each skill, % remote
- custom sort order of seniority levels
- slicers for voivodeship, level and contract type, synced across pages

**Page 2 – Contracts and salaries**

![Dashboard – contracts and salaries](images/umowy.png)

## Key insights
- **SQL is a must-have** – required in 90% of offers, followed by Power BI (62.5%) and Python (~48%). Tableau appears in only 22.5%.
- **Salary grows strongly with seniority** – median monthly pay goes from about 2.6k PLN (Intern) to about 20k PLN (Senior).
- **Hybrid work dominates** – 72.5% of offers are hybrid, only 12.5% fully remote.
- **Warsaw has the most offers**, followed by Kraków and Wrocław.
- **B2B is more common at higher levels** (about 75% for Seniors, none for Interns), and B2B offers have a much higher median hourly rate – partly because they are mostly senior roles.

## Limitations
- Small sample (40 offers) collected by hand – results show trends, not exact market values.
- Salary was given in only 20 of 40 offers, so salary charts are based on 20 offers.

## Repository structure
```
├── data/        raw CSV and cleaned Excel file
├── src/         data collection and cleaning scripts
├── dashboard/   Power BI file (.pbix)
├── images/      dashboard screenshots
└── README.md
```

## Author
Szymon Bochenek – [LinkedIn](https://www.linkedin.com/in/szymon-bochenek-48b16641a/)
