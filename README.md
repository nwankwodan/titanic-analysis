# Titanic Data Analysis

This project performs exploratory data analysis on the Titanic passenger dataset.

## Steps
1. Loaded data from CSV.
2. Cleaned missing values: dropped Cabin, filled Age with median, filled Embarked with mode.
3. Analyzed survival rates by gender, class, and age.
4. Generated visualizations.

## Key Findings
- Females had a much higher survival rate than males.
- First-class passengers survived at a higher rate.
- Children (under 10) had better survival odds.

## Files
- `scripts/analysis.py` – main analysis script
- `data/titanic_clean.csv` – cleaned dataset
- `images/` – plots