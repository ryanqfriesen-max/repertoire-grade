# Pitch Repertoire Grade (PRG)

A transparent, open-source pitcher valuation model that evaluates arsenals as systems — accounting for how each pitch plays off the others, not just in isolation.

## Motivation

Existing public pitch quality models (Stuff+, PitchingBot, Arsenal+, aStuff+ v2) have advanced public understanding of pitcher evaluation considerably, but they leave room on the arsenal-context side: a 14-inch sweeper from a pitcher with a 95 mph riding fastball is a different weapon than the same sweeper from a pitcher with an 88 mph sinker, even if the pitches are mechanically identical.

PRG aims to:

1. Build a transparent baseline stuff model from public Statcast data
2. Layer arsenal-context features on top — velocity separation, movement separation, tunneling proxies
3. Produce a single 100-centered grade per pitch and per pitcher that captures both isolated stuff and arsenal interactions
4. Apply it to a working case study (the Kai-Wei Teng trade) to demonstrate value

## Project Status

Under active development. Currently in Phase 1: Run Value Foundation.

## Structure
repertoire-grade/
├── data/                   # raw and processed Statcast data (not committed)
├── notebooks/              # exploratory and analysis notebooks
├── src/                    # reusable Python modules
│   ├── data.py             # data pulls and caching
│   ├── features.py         # pitch shape calculations, conversions
│   └── visualization.py    # plotting utilities
├── outputs/                # final charts and tables
├── requirements.txt
└── README.md

## Setup

```bash
# Clone the repo
git clone https://github.com/[username]/repertoire-grade.git
cd repertoire-grade

# Create a virtual environment
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1   # Windows
# source .venv/bin/activate    # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

## Roadmap

- [ ] **Phase 1**: Run value foundation — attach pitch-level run values to Statcast data
- [ ] **Phase 2**: Per-pitch comp rankings — for each pitch in an arsenal, where does it rank league-wide
- [ ] **Phase 3**: Baseline Stuff+ model — XGBoost on physical features only
- [ ] **Phase 4**: Arsenal-context features — velocity separation, movement separation, tunneling proxies
- [ ] **Phase 5**: PRG v1 — combined arsenal-aware pitcher grade
- [ ] **Phase 6**: Case study writeup — "What the Astros Saw" piece

## Author

Ryan Friesen — Applied Analytics M.S., former college pitcher and catcher. Building toward baseball R&D.

## License

MIT