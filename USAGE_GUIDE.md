# Population Synthesis Usage Guide

## Overview

This system generates synthetic populations for traffic forecasting and simulation using census data. It can work with real Census Bureau data or synthetic data for demonstration purposes.

## Table of Contents

1. [Quick Start](#quick-start)
2. [Data Requirements](#data-requirements)
3. [Using PopulationSim](#using-populationsim)
4. [Workflow Steps](#workflow-steps)
5. [Output Files](#output-files)
6. [Advanced Usage](#advanced-usage)

---

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Basic Example

```bash
python main.py
```

This will:
- Create example census control data
- Generate seed household/person populations
- Run population synthesis
- Generate trips for traffic simulation
- Create summary reports and visualizations

### 3. View Results

Check the `outputs/` directory for:
- `synthetic_households.csv` - Synthetic household data
- `synthetic_persons.csv` - Synthetic person data
- `synthetic_trips.csv` - Generated trips
- `summary_report.txt` - Statistical summary
- `figures/` - Visualization plots

---

## Data Requirements

### Control Totals (Required)

Control totals define the target demographic characteristics for each zone (TAZ). Create a CSV file with columns like:

```csv
TAZ,total_households,total_population,hh_size_1,hh_size_2,income_low,income_med,workers_0,workers_1,...
1,450,1200,150,180,120,200,100,220,...
2,680,1850,200,280,180,320,150,340,...
```

Place in: `data/controls/`

### Seed Population (Required)

Seed population provides example households and persons to be replicated. Two files needed:

**seed_households.csv:**
```csv
hh_id,hh_size,hh_income,hh_workers,hh_vehicles,hh_type
1,2,med,1,1,family
2,1,low,0,0,single
3,4,high,2,2,family
```

**seed_persons.csv:**
```csv
person_id,hh_id,age_group,is_worker,sex,has_license
1,1,35-64,True,F,True
2,1,35-64,False,M,True
3,2,65+,False,F,True
```

Place in: `data/seed/`

### Census Data (Optional)

You can fetch real census data using the Census API:

```python
from scripts.census_data_fetcher import CensusDataFetcher

fetcher = CensusDataFetcher(api_key='YOUR_API_KEY')
data = fetcher.fetch_acs_data(year=2021, state='06', county='001')
```

Get an API key at: https://api.census.gov/data/key_signup.html

---

## Using PopulationSim

This project uses simplified algorithms, but you can integrate with the full **PopulationSim** package:

### Install PopulationSim

```bash
pip install populationsim
```

### Configuration

PopulationSim uses YAML configuration files. See `configs/populationsim_settings.yaml` for an example.

### Run PopulationSim

```python
import populationsim as ps

# Load configuration
config = ps.config.load_config('configs/populationsim_settings.yaml')

# Run synthesis
ps.run(config)
```

**Key Features:**
- Iterative Proportional Fitting (IPF)
- Integerization algorithms
- Multi-geography balancing
- Quality control metrics

**Documentation:** https://activitysim.github.io/populationsim/

---

## Workflow Steps

### Step 1: Prepare Control Data

```python
from main import PopulationSynthesizer

synthesizer = PopulationSynthesizer()
synthesizer.setup_census_data('path/to/census_data.csv')
```

Or create custom controls:

```bash
python examples/custom_controls.py
```

### Step 2: Create Seed Population

```python
synthesizer.create_seed_population()
```

This creates representative households and persons based on demographic distributions.

### Step 3: Run Population Synthesis

```python
households, persons = synthesizer.run_population_synthesis()
```

This reweights and samples seed population to match control totals for each zone.

**Algorithm Options:**
- **IPF (Iterative Proportional Fitting)**: Adjusts weights to match marginal distributions
- **MCMC (Monte Carlo Markov Chain)**: Stochastic sampling approach
- **Simulated Annealing**: Optimization-based approach

### Step 4: Generate Trips

```python
trips = synthesizer.generate_trips(persons)
```

Generates trips based on:
- Person attributes (worker status, age)
- Activity patterns (work, shopping, recreation)
- Time-of-day distributions
- Mode choice

### Step 5: Export for Simulation

```python
# CSV format
synthesizer.export_for_simulation(trips, format='csv')

# SUMO format
synthesizer.export_for_simulation(trips, format='sumo')

# MATSim format
synthesizer.export_for_simulation(trips, format='matsim')
```

### Step 6: Visualize Results

```python
from scripts.visualization import PopulationVisualizer

visualizer = PopulationVisualizer()
visualizer.generate_all_plots()
```

---

## Output Files

### Synthetic Population

**synthetic_households.csv** - Household characteristics:
- Household ID, TAZ
- Household size, income, workers, vehicles
- Household type

**synthetic_persons.csv** - Person characteristics:
- Person ID, Household ID, TAZ
- Age group, sex, worker status
- Driver license status

### Trips

**synthetic_trips.csv** - Trip records:
- Trip ID, Person ID, Household ID
- Origin TAZ, Destination TAZ
- Trip purpose, departure time
- Travel mode

### Simulation Formats

**sumo_trips.xml** - SUMO traffic simulator format:
```xml
<trip id="1" depart="28800" from="taz_1" to="taz_5" type="car"/>
```

**matsim_plans.xml** - MATSim format:
```xml
<person id="1">
  <plan selected="yes">
    <activity type="home" x="1" y="0" end_time="08:00:00"/>
    <leg mode="car"/>
    <activity type="work" x="5" y="0" end_time="17:00:00"/>
  </plan>
</person>
```

### Reports

**summary_report.txt** - Statistical summary with:
- Household statistics (size, income, workers distribution)
- Person statistics (age, worker status)
- Trip statistics (purpose, mode, temporal patterns)
- Spatial distribution by TAZ

### Visualizations (figures/)

1. **household_distributions.png** - Size, income, workers, vehicles
2. **person_distributions.png** - Age groups, worker status
3. **trip_distributions.png** - Purpose, mode, departure time
4. **spatial_distribution.png** - Population and households by TAZ
5. **od_matrix.png** - Origin-Destination heatmap
6. **temporal_patterns.png** - Hourly trip patterns

---

## Advanced Usage

### Custom Trip Generation

Modify trip generation in `main.py`:

```python
def custom_trip_generation(persons):
    # Your custom logic
    trips = []
    for person in persons:
        if person['is_worker']:
            # Generate work trips
            trips.append(create_work_trip(person))
        # Add other trip types
    return pd.DataFrame(trips)
```

### Integration with Activity Models

For detailed activity-based modeling, integrate with **ActivitySim**:

```bash
pip install activitysim
```

ActivitySim provides:
- Detailed activity scheduling
- Tour-based modeling
- Mode choice models
- Destination choice models

### Using Real PUMS Data

Download PUMS data from Census Bureau:

1. Visit: https://www2.census.gov/programs-surveys/acs/data/pums/
2. Download household and person files
3. Place in `data/seed/`
4. Update `main.py` to read PUMS format

### Traffic Assignment

Export trips to traffic assignment tools:

- **SUMO**: Free, open-source microscopic simulator
- **MATSim**: Agent-based transport simulation
- **TransCAD/Cube/Visum**: Commercial planning software

### Validation

Compare synthetic population to census targets:

```python
from scripts.validation import validate_population

validate_population(
    synthetic_data='outputs/synthetic_households.csv',
    controls='data/controls/taz_controls.csv'
)
```

---

## Examples

### Example 1: Simple Workflow

```bash
python examples/simple_example.py
```

Runs complete workflow with synthetic data.

### Example 2: Census API

```bash
python examples/with_census_api.py
```

Fetches real census data from API.

### Example 3: Custom Controls

```bash
python examples/custom_controls.py
```

Creates custom control totals from local data.

---

## Troubleshooting

### Issue: Population doesn't match controls

**Solution:** Adjust reweighting parameters or use full PopulationSim with IPF.

### Issue: Unrealistic trip patterns

**Solution:** Refine trip generation rules in `generate_trips()` method.

### Issue: Census API errors

**Solution:** Check API key, rate limits, and geography codes.

---

## References

1. **PopulationSim**: https://github.com/ActivitySim/populationsim
2. **ActivitySim**: https://activitysim.github.io/
3. **Census API**: https://www.census.gov/data/developers.html
4. **PUMS Data**: https://www.census.gov/programs-surveys/acs/microdata.html
5. **SUMO**: https://www.eclipse.org/sumo/
6. **MATSim**: https://www.matsim.org/

---

## Support

For questions or issues:
1. Check documentation above
2. Review example scripts in `examples/`
3. Consult PopulationSim documentation
4. Review Census Bureau data documentation

---

## Citation

If using this tool for research, cite:

- ActivitySim Consortium (2021). PopulationSim: Population Synthesis Tool
- U.S. Census Bureau, American Community Survey

