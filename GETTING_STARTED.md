# Getting Started with Population Synthesis

## Introduction

This project provides tools for generating synthetic populations based on census data for traffic forecasting and simulation. It's designed to be practical and uses established tools like PopulationSim when possible.

## What This System Does

1. **Processes Census Data**: Integrates census data (ACS, PUMS) as control totals
2. **Creates Synthetic Populations**: Generates households and persons matching census distributions
3. **Generates Trips**: Creates realistic trip patterns for traffic simulation
4. **Exports Data**: Outputs in formats ready for traffic simulators (SUMO, MATSim, etc.)

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

### Step 1: Install Python Packages

```bash
pip install -r requirements.txt
```

This installs:
- `populationsim` - Population synthesis engine (from ActivitySim)
- `pandas`, `numpy` - Data processing
- `matplotlib`, `seaborn` - Visualization
- `geopandas` - Spatial data handling
- Other utilities

### Step 2: (Optional) Get Census API Key

If you want to use real census data:

1. Visit: https://api.census.gov/data/key_signup.html
2. Request a free API key
3. Save your key for use in scripts

## Quick Start - 3 Simple Steps

### Option 1: Run Complete Example

```bash
python main.py
```

This will:
- ✅ Generate example census data
- ✅ Create seed population
- ✅ Run population synthesis
- ✅ Generate trips
- ✅ Create reports and visualizations

**Output Location**: `outputs/` directory

### Option 2: Run Simple Example

```bash
python examples/simple_example.py
```

Same as Option 1, with step-by-step progress.

### Option 3: Use Custom Data

```bash
# First, create custom control totals
python examples/custom_controls.py

# Then run synthesis with your data
python main.py
```

## Understanding the Workflow

### 1. Control Totals (Target Demographics)

Control totals define what the population should look like:

```
TAZ 1: 450 households, 1200 people, 150 single-person households, ...
TAZ 2: 680 households, 1850 people, 200 single-person households, ...
```

**Source**: Census data, planning documents, surveys

### 2. Seed Population (Sample Data)

Representative households and persons to be replicated:

```
Household 1: 2 people, medium income, 1 worker, 1 vehicle
Household 2: 1 person, low income, 0 workers, 0 vehicles
...
```

**Source**: Census PUMS (Public Use Microdata Sample)

### 3. Population Synthesis (Reweighting)

Replicates seed households to match control totals for each zone.

**Algorithm**: Iterative Proportional Fitting (IPF) or Monte Carlo

### 4. Trip Generation

Creates trips for each person based on:
- Demographics (age, worker status)
- Activity patterns
- Time of day
- Travel mode

### 5. Export for Simulation

Converts to traffic simulator formats:
- **CSV**: Universal format
- **SUMO**: Open-source traffic simulator
- **MATSim**: Agent-based transport simulation

## Project Structure

```
pop_sim/
│
├── main.py                          # Main synthesis script
├── requirements.txt                 # Python dependencies
├── README.md                        # Project overview
├── USAGE_GUIDE.md                  # Detailed usage instructions
├── GETTING_STARTED.md              # This file
│
├── data/                           # Data directory
│   ├── census/                     # Census data files
│   ├── seed/                       # Seed population (PUMS)
│   └── controls/                   # Control totals by zone
│
├── configs/                        # Configuration files
│   └── populationsim_settings.yaml # PopulationSim config
│
├── outputs/                        # Generated outputs
│   ├── synthetic_households.csv    # Synthetic households
│   ├── synthetic_persons.csv       # Synthetic persons
│   ├── synthetic_trips.csv         # Generated trips
│   ├── sumo_trips.xml             # SUMO format
│   ├── matsim_plans.xml           # MATSim format
│   ├── summary_report.txt         # Statistics
│   └── figures/                   # Visualizations
│
├── scripts/                        # Utility scripts
│   ├── census_data_fetcher.py     # Census API integration
│   └── visualization.py           # Plotting tools
│
└── examples/                       # Example workflows
    ├── simple_example.py          # Basic example
    ├── with_census_api.py         # Using Census API
    └── custom_controls.py         # Custom data example
```

## Output Files Explained

### synthetic_households.csv
Synthetic household records with:
- Household ID, TAZ location
- Size, income, workers, vehicles
- Type (single, family, etc.)

### synthetic_persons.csv
Synthetic person records with:
- Person ID, Household ID
- Age, sex, worker status
- License, employment

### synthetic_trips.csv
Trip records with:
- Origin/Destination TAZs
- Trip purpose (work, shopping, etc.)
- Departure time
- Travel mode (car, transit, walk, bike)

### Visualizations (figures/)
- Demographic distributions
- Trip patterns
- O-D matrix heatmap
- Temporal patterns

## Common Use Cases

### Use Case 1: Traffic Impact Study
Generate population for specific area to assess traffic impacts:

```python
from main import PopulationSynthesizer

synthesizer = PopulationSynthesizer()
synthesizer.setup_census_data('my_study_area.csv')
households, persons = synthesizer.run_population_synthesis()
trips = synthesizer.generate_trips(persons)
```

### Use Case 2: Scenario Planning
Compare different demographic scenarios:

```python
# Scenario 1: Current conditions
trips_current = synthesizer.generate_trips(persons_current)

# Scenario 2: Future growth
trips_future = synthesizer.generate_trips(persons_future)

# Compare trip patterns
```

### Use Case 3: Transit Planning
Focus on transit-oriented demographics:

```python
# Filter for transit-accessible zones
transit_zones = [1, 2, 5, 7]
transit_population = persons[persons['TAZ'].isin(transit_zones)]
transit_trips = synthesizer.generate_trips(transit_population)
```

## Visualizing Results

```bash
python scripts/visualization.py
```

Or in Python:

```python
from scripts.visualization import PopulationVisualizer

visualizer = PopulationVisualizer()
visualizer.generate_all_plots()
```

Generates:
- 📊 Demographic distributions
- 🗺️ Spatial distributions
- 🚗 Trip patterns
- ⏰ Temporal patterns
- 🔄 O-D matrix

## Integration with Traffic Simulators

### SUMO (Simulation of Urban MObility)

1. Export trips: Already done (`sumo_trips.xml`)
2. Create network: Use SUMO netconvert
3. Run simulation: `sumo-gui -n network.net.xml -r sumo_trips.xml`

**Docs**: https://www.eclipse.org/sumo/

### MATSim (Multi-Agent Transport Simulation)

1. Export plans: Already done (`matsim_plans.xml`)
2. Create config: Define network, simulation parameters
3. Run: `java -jar matsim.jar config.xml`

**Docs**: https://www.matsim.org/

### Commercial Tools (TransCAD, Cube, Visum)

Export as CSV and import into your tool's format.

## Using Real Census Data

### Option A: Census API

```python
from scripts.census_data_fetcher import CensusDataFetcher

fetcher = CensusDataFetcher(api_key='YOUR_KEY')
data = fetcher.fetch_acs_data(year=2021, state='06', county='001')
```

### Option B: Download PUMS

1. Visit: https://www2.census.gov/programs-surveys/acs/data/pums/
2. Download household and person files
3. Place in `data/seed/`

### Option C: Local Data

Use your own surveys or planning data:

```python
import pandas as pd

controls = pd.read_csv('your_data.csv')
# Ensure columns match expected format
```

## Validation

Check synthetic population quality:

```python
# Compare synthetic to targets
synthetic_hh_by_taz = households.groupby('TAZ').size()
control_hh_by_taz = controls['total_households']

difference = synthetic_hh_by_taz - control_hh_by_taz
percent_error = (difference / control_hh_by_taz * 100)

print(f"Average error: {percent_error.abs().mean():.2f}%")
```

## Troubleshooting

### Problem: "Module not found" errors

**Solution**: 
```bash
pip install -r requirements.txt
```

### Problem: Population doesn't match controls exactly

**Solution**: This is normal with simple sampling. Use full PopulationSim for exact matching:
```bash
pip install populationsim
```

### Problem: Unrealistic trip patterns

**Solution**: Calibrate trip generation parameters in `main.py`:
- Adjust trip rates by demographics
- Refine time-of-day distributions
- Update mode choice probabilities

### Problem: Census API errors

**Solution**: 
- Check API key is valid
- Verify geography codes (state, county FIPS)
- Check rate limits (not exceeded)

## Next Steps

1. ✅ Run basic example: `python main.py`
2. ✅ Review outputs in `outputs/` directory
3. ✅ Examine visualizations in `outputs/figures/`
4. 📚 Read `USAGE_GUIDE.md` for advanced features
5. 🔧 Customize for your specific needs
6. 🎓 Explore integration with PopulationSim/ActivitySim

## Resources

### Documentation
- **PopulationSim**: https://activitysim.github.io/populationsim/
- **ActivitySim**: https://activitysim.github.io/
- **Census API**: https://www.census.gov/data/developers/guidance/api-user-guide.html

### Data Sources
- **Census PUMS**: https://www.census.gov/programs-surveys/acs/microdata.html
- **ACS Data**: https://data.census.gov/
- **Geography Reference**: https://www.census.gov/geographies.html

### Traffic Simulation
- **SUMO**: https://www.eclipse.org/sumo/
- **MATSim**: https://www.matsim.org/
- **ActivitySim**: https://activitysim.github.io/

## Support

For help:
1. Check this guide and `USAGE_GUIDE.md`
2. Review example scripts in `examples/`
3. Consult tool documentation (PopulationSim, Census API, etc.)
4. Check output logs for error messages

## Tips for Success

1. **Start Simple**: Use example data first, then integrate real data
2. **Validate Often**: Check synthetic population matches targets
3. **Calibrate**: Adjust parameters based on local conditions
4. **Document**: Keep notes on data sources and assumptions
5. **Iterate**: Refine model based on results

---

**Ready to start?** Run:
```bash
python main.py
```

Then explore the outputs in the `outputs/` directory!

