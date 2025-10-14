"""
Example using Census API to fetch real census data
"""

import sys
sys.path.append('..')

from scripts.census_data_fetcher import CensusDataFetcher
from main import PopulationSynthesizer


def run_with_census_api():
    """
    Run population synthesis with real census data from API
    """
    print("=" * 70)
    print("POPULATION SYNTHESIS WITH CENSUS API")
    print("=" * 70)
    print()
    
    # Step 1: Fetch census data
    print("NOTE: You need a Census API key to use this example")
    print("Get one at: https://api.census.gov/data/key_signup.html")
    print()
    
    api_key = input("Enter your Census API key (or press Enter to skip): ").strip()
    
    if api_key:
        print("\nFetching census data from API...")
        fetcher = CensusDataFetcher(api_key=api_key)
        
        # Fetch ACS data for California (state FIPS: 06)
        acs_data = fetcher.fetch_acs_data(
            year=2021,
            geography='tract',
            state='06',  # California
            county='001',  # Alameda County
        )
        
        if not acs_data.empty:
            print(f"Fetched {len(acs_data)} census tracts")
            
            # Create control totals
            fetcher.create_control_totals(
                acs_data,
                output_file='../data/controls/census_controls.csv'
            )
            
            print("\nNow running population synthesis with census data...")
            # Continue with population synthesis using the fetched data
            # (This would require mapping census data to PopulationSim format)
            
        else:
            print("Failed to fetch census data. Check your API key and parameters.")
    
    else:
        print("\nSkipping Census API fetch. Using example data instead...")
        print("Run main.py for a complete example with synthetic data.")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    run_with_census_api()

