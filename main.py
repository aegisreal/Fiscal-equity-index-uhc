import numpy as np
import pandas as pd

# Define the list of districts
districts = [f'District {i+1}' for i in range(30)]

# Simulate district-level data
n = len(districts)
df = pd.DataFrame({
    'district': districts,
    'population': np.random.randint(50_000, 500_000, n),
    'poverty_rate': np.random.beta(2, 5, n),
    'hiv_prevalence': 0.03 + np.random.exponential(0.01, n),
    'maternal_mortality_ratio': np.random.poisson(150, n),
    'allocated_budget_per_capita': np.random.uniform(5, 50, n)
})

# Need index: weighted combo of poverty, disease burden
df['health_need_index'] = (
    df['poverty_rate'] * 0.3 +
    df['hiv_prevalence'] * 0.4 +
    (df['maternal_mortality_ratio'] / 1000) * 0.3
)

# Fair allocation benchmark: budget should match need
total_budget = (df['population'] * df['allocated_budget_per_capita']).sum()
fair_budget_per_capita = total_budget / df['population'].sum()
df['expected_budget_per_capita'] = fair_budget_per_capita * df['health_need_index']

# Equity gap
df['fiscal_equity_gap'] = df['allocated_budget_per_capita'] - df['expected_budget_per_capita']

# Generate Index (0–100): higher = more equitable
max_gap = df['fiscal_equity_gap'].abs().max()
df['equity_score'] = 100 * (1 - (df['fiscal_equity_gap'].abs() / max_gap))

print(f"Average Fiscal Equity Score: {df['equity_score'].mean():.1f}/100")
