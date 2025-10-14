# Population Synthesis for Traffic Forecasting and Simulation

A complete system for generating synthetic populations from census data for traffic forecasting and simulation, leveraging **PopulationSim** (from ActivitySim) and Census Bureau data sources.

## 🎯 What This Does

Creates realistic synthetic populations that match census demographics, then generates trip patterns for traffic simulation:

1. **Integrates Census Data** → Control totals from ACS/PUMS
2. **Synthesizes Population** → Households and persons matching demographics
3. **Generates Trips** → Realistic travel patterns (work, shopping, etc.)
4. **Exports for Simulation** → SUMO, MATSim, CSV formats

Perfect for: Traffic impact studies, transportation planning, scenario analysis, microsimulation

## ⚡ Quick Start (3 Steps)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Example (Windows)
```bash
run_example.bat
```

Or directly:
```bash
python main.py
```

### 3. View Results
Check `outputs/` directory for:
- Synthetic population files (CSV)
- Trip data for simulation
- Summary statistics
- Visualizations

**That's it!** You now have a synthetic population ready for traffic simulation.

## 📁 Key Files

| File | Purpose |
|------|---------|
| **GETTING_STARTED.md** | 👈 **START HERE** - Quick start guide |
| **USAGE_GUIDE.md** | Comprehensive usage documentation |
| **PROJECT_OVERVIEW.md** | System architecture and concepts |
| `main.py` | Main synthesis workflow |
| `run_example.bat` | Windows helper script |

## 📊 What You Get

### Data Files (outputs/)
- `synthetic_households.csv` - Household demographics
- `synthetic_persons.csv` - Person demographics  
- `synthetic_trips.csv` - Trip records with O-D, time, mode
- `sumo_trips.xml` - SUMO traffic simulator format
- `matsim_plans.xml` - MATSim format
- `summary_report.txt` - Statistical summary

### Visualizations (outputs/figures/)
- Demographic distributions (age, income, household size)
- Trip patterns (purpose, mode, time-of-day)
- Origin-Destination matrix heatmap
- Spatial and temporal analysis

## 🔧 Features

✅ **Census Data Integration**
- US Census API support
- PUMS (Public Use Microdata Sample) integration
- Custom local data support

✅ **Population Synthesis Algorithms**
- Iterative Proportional Fitting (IPF)
- Monte Carlo methods
- Multi-zone balancing

✅ **Trip Generation**
- Activity-based patterns
- Mode choice (auto, transit, walk, bike)
- Time-of-day distributions
- Trip purpose classification

✅ **Simulation Export**
- SUMO (open-source microsimulation)
- MATSim (agent-based simulation)
- Universal CSV format

✅ **Analysis Tools**
- Statistical validation
- Visualization suite
- Summary reporting

## 📚 Documentation

1. **[GETTING_STARTED.md](GETTING_STARTED.md)** - Installation and quick start
2. **[USAGE_GUIDE.md](USAGE_GUIDE.md)** - Detailed usage and customization
3. **[PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md)** - Architecture and concepts

## 💡 Example Workflows

### Basic Example
```bash
python main.py
```
Generates synthetic population with example data

### With Census API
```bash
python examples/with_census_api.py
```
Fetch real census data (requires API key)

### Custom Controls
```bash
python examples/custom_controls.py
```
Use your own demographic data

## 🗂️ Project Structure

```
pop_sim/
├── main.py                    # Main synthesis script
├── requirements.txt           # Dependencies (PopulationSim, etc.)
├── run_example.bat           # Windows helper
│
├── data/                     # Input data
│   ├── census/              # Census data files
│   ├── seed/                # Seed population (PUMS)
│   └── controls/            # Control totals by zone
│
├── outputs/                  # Generated results
│   ├── synthetic_*.csv      # Population and trips
│   ├── sumo_trips.xml       # SUMO format
│   ├── matsim_plans.xml     # MATSim format
│   ├── summary_report.txt   # Statistics
│   └── figures/             # Visualizations
│
├── scripts/                  # Utilities
│   ├── census_data_fetcher.py
│   └── visualization.py
│
├── examples/                 # Example workflows
│   ├── simple_example.py
│   ├── with_census_api.py
│   └── custom_controls.py
│
└── docs/                     # Documentation
    ├── GETTING_STARTED.md
    ├── USAGE_GUIDE.md
    └── PROJECT_OVERVIEW.md
```

## 🔗 Integration

### Traffic Simulators
- **SUMO**: `sumo-gui -n network.xml -r outputs/sumo_trips.xml`
- **MATSim**: Use `outputs/matsim_plans.xml` as plans file
- **Others**: Import CSV files

### Census Data Sources
- **Census API**: Sign up at https://api.census.gov/data/key_signup.html
- **PUMS Data**: https://www2.census.gov/programs-surveys/acs/data/pums/
- **ACS Data**: https://data.census.gov/

### Activity Models
- Integrate with **ActivitySim** for detailed activity-based modeling
- Compatible with tour-based and activity-based frameworks

## 🛠️ Requirements

- Python 3.8 or higher
- See `requirements.txt` for packages
- Optional: Census API key for real data

## 📖 References

### Tools
- **PopulationSim**: https://github.com/ActivitySim/populationsim
- **ActivitySim**: https://activitysim.github.io/
- **SUMO**: https://www.eclipse.org/sumo/
- **MATSim**: https://www.matsim.org/

### Data
- **Census API**: https://www.census.gov/data/developers.html
- **PUMS**: https://www.census.gov/programs-surveys/acs/microdata.html

## 🚀 Next Steps

1. **Run the example**: `python main.py` or `run_example.bat`
2. **Explore outputs**: Check `outputs/` directory
3. **Read docs**: Start with `GETTING_STARTED.md`
4. **Customize**: Modify for your specific needs
5. **Integrate**: Connect with your traffic simulator

## 📝 License

This is a demonstration/educational project. For production use, follow PopulationSim and Census Bureau licensing terms.

## 🤝 Support

- Check documentation files
- Review example scripts
- Consult PopulationSim docs: https://activitysim.github.io/populationsim/

---

**Ready to start?** 

```bash
python main.py
```

Then check `outputs/summary_report.txt` for results!

