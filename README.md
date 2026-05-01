# The Geography of Brilliance

Measuring scientific concentration using the Herfindahl-Hirschman Index (HHI), then normalizing Nobel outcomes by population, GDP, and long-term R&D investment.

| Field | Value |
|---|---|
| Author | Krish Gupta |
| Tools | Python, Pandas, NumPy, Matplotlib, Seaborn |
| Dataset | Nobel Prize laureates (1901-2023), plus GDP/population and R&D data |
| Core metric | Herfindahl-Hirschman Index (HHI) |

---

## Why HHI?

HHI is a standard concentration metric from economics/antitrust:

$$
HHI = \sum_{i=1}^{N} s_i^2
$$

Where `s_i` is each country's share of Nobel prizes in a period.

- `0` means fully distributed outcomes
- `1` means full concentration (monopoly-like)
- In antitrust practice, `HHI > 0.25` is treated as highly concentrated

This project applies that framework to Nobel science outcomes to ask:

> Is scientific excellence broadly distributed, or concentrated among a small group of countries?

---

## Data scope

- Nobel dataset filtered to **individual laureates** (organizations excluded)
- Science categories analyzed: **Physics, Chemistry, Medicine, Economics**
- External merge data:
  - country population and GDP
  - R&D spending as percent of GDP

---

## Project structure

```text
Geography_of_Brilliance/
|- data/
|- outputs/
|- scripts/
|  \- run_analysis.py
|- src/geography_of_brilliance/
|  |- analysis.py
|  |- cleaning.py
|  |- cli.py
|  |- constants.py
|  |- io.py
|  |- pipeline.py
|  |- visualization.py
|  \- config/*.json
|- tests/
|- pyproject.toml
\- README.md
```

---

## Quick start

```powershell
cd path\to\Geography_of_Brilliance
python -m pip install -e .[dev]
```

Run the full analysis:

```powershell
geography-analysis
```

Or:

```powershell
python .\scripts\run_analysis.py
```

Run checks:

```powershell
ruff check .
pytest -q
```

---

## Methodology

1. Clean and normalize country labels across historical entities and modern nations.
2. Compute decade-level HHI for science Nobel outcomes.
3. Compute country-level normalized metrics:
   - prizes per 100 million people
   - prizes per trillion USD GDP
4. Analyze R&D trajectories (India vs peers) and apply Nobel lag logic (20-30 years).
5. Generate publication-style visual outputs.

---

## Key findings

### 1) Science is concentrated

HHI rises through the 20th century and peaks in the 1990s at ~0.293 (above the 0.25 high concentration threshold), then declines in recent decades as participation broadens.

### 2) Absolute counts can mislead

Raw totals favor large countries. After normalization, small high-investment countries often dominate efficiency rankings.

### 3) The USA paradox

The United States leads in absolute Nobel count, but its per-capita rank is much lower. It is both a high-output ecosystem and a global talent absorber.

### 4) China vs India divergence

Both began from similar R&D levels in the 1990s. China moved to >2% R&D/GDP while India remained near ~0.6%. With Nobel lag, the full output effect appears later.

### 5) India's structural gap

India's challenge is not raw talent supply; it is conversion and retention capacity:

- sustained R&D underinvestment
- institutional bottlenecks
- high outbound talent flow

### 6) Nobel is lagging, not real-time

Prize outcomes reflect research investments from decades earlier, so today's budget decisions shape results in the 2030s-2050s.

---

## Generated outputs

Running the pipeline produces:

- `outputs/output1_hhi.png`
- `outputs/output2_normalized_rankings.png`
- `outputs/output3_rd_trajectory.png`
- `outputs/output4_india_reality.png`
- `outputs/output5_key_findings.png`

---

## Notes

- This project is designed as an analytical diagnostic, not a leaderboard.
- Interpretations in this analysis are based on historical data and normalization assumptions.

---

## Credit

Analysis by **Krish Gupta**  
LinkedIn: `linkedin.com/in/krishurl`
