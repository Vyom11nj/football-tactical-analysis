# ⚽ Football Tactical Analysis Using Training Data

Data-driven tactical analysis of football matches from raw player tracking and event data. Built as my **MSc Data Science dissertation** at the University of Greenwich, this project turns positional and event data into interactive tactical insights — formations, passing networks, pressing, space control, and physical output.

## 🎯 Overview

Using broadcast-style tracking data (25 fps player + ball coordinates) and event data, the project computes and visualises a range of tactical and physical metrics, and serves them through an interactive **Dash** dashboard.

## 📊 Analyses included

| Module | What it shows |
|---|---|
| `formation_detection.py` | Detects and visualises team formations from average positions |
| `passing_network.py` / `passing_network1.py` | Passing networks weighted by pass volume between players |
| `convex_hull_home.py` / `convex_hull_away.py` | Team shape and space occupation via convex hulls |
| `average_position_home.py` | Average player positions across a match |
| `player_heatmap.py` | Individual player positional heatmaps |
| `ball_possession_map.py` | Spatial map of possession and ball location |
| `home_team_distance_covered.py` / `away_team_distance_covered.py` | Physical output — distance covered per player |
| `advanced_metrics.py` | Additional derived tactical metrics |
| `app.py` | Interactive Dash dashboard tying the analyses together |

## 🛠️ Tech stack

- **Python** — pandas, NumPy
- **Visualisation** — Plotly, Matplotlib, [mplsoccer](https://mplsoccer.readthedocs.io/)
- **Geometry** — SciPy (ConvexHull)
- **Dashboard** — Dash

## 📁 Structure

```
Football-Tactical-Analysis/
├── scripts/        # Analysis modules + Dash app
├── data/           # Sample tracking & event data (Metrica-style)
├── outputs/        # Generated visualisations
└── requirements.txt
```

## 🚀 Getting started

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run an individual analysis
python scripts/formation_detection.py

# Or launch the interactive dashboard
python scripts/app.py
```

> **Note:** some scripts reference local data paths — update the file paths near the top of each script (or in `app.py`) to point at the `data/` folder in this repo.

## 📄 Dissertation

The full written dissertation, *"Tactical Analysis Using Training Data,"* accompanies this codebase as part of my MSc Data Science.

## 📫 Contact

**Vyom Chaplot** — vyomchaplot11@gmail.com · [LinkedIn](https://www.linkedin.com/in/vyomchaplot)
