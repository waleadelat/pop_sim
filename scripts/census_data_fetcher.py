"""
Census data fetcher using Census API
Fetches data from US Census Bureau API
"""

import pandas as pd
import requests
import json
import logging
from typing import List, Dict, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CensusDataFetcher:
    """
    Fetch census data from US Census Bureau API
    """
    
    BASE_URL = "https://api.census.gov/data"
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Census API fetcher
        
        Args:
            api_key: Census API key (get from https://api.census.gov/data/key_signup.html)
        """
        self.api_key = api_key
        
    def fetch_acs_data(self, 
                       year: int = 2021,
                       geography: str = "tract",
                       state: str = "*",
                       county: str = "*",
                       variables: Optional[List[str]] = None) -> pd.DataFrame:
        """
        Fetch American Community Survey (ACS) data
        
        Args:
            year: Census year
            geography: Geographic level (tract, block group, county, etc.)
            state: State FIPS code or "*" for all
            county: County FIPS code or "*" for all
            variables: List of variable codes to fetch
            
        Returns:
            DataFrame with census data
        """
        logger.info(f"Fetching ACS {year} data for {geography}...")
        
        # Default variables if none provided
        if variables is None:
            variables = [
                'B01001_001E',  # Total population
                'B11001_001E',  # Total households
                'B25024_001E',  # Housing units
                'B19013_001E',  # Median household income
                'B08201_001E',  # Households by vehicles available
            ]
        
        # Build API URL
        url = f"{self.BASE_URL}/{year}/acs/acs5"
        
        params = {
            'get': ','.join(['NAME'] + variables),
            'for': f'{geography}:*',
        }
        
        if state != "*":
            params['in'] = f'state:{state}'
            if county != "*":
                params['in'] += f' county:{county}'
        
        if self.api_key:
            params['key'] = self.api_key
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            df = pd.DataFrame(data[1:], columns=data[0])
            
            logger.info(f"Fetched {len(df)} records")
            return df
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching census data: {e}")
            return pd.DataFrame()
    
    def fetch_pums_data(self, 
                        year: int = 2021,
                        state: str = "06",
                        sample: str = "1") -> Dict[str, pd.DataFrame]:
        """
        Fetch Public Use Microdata Sample (PUMS) data
        
        Args:
            year: Census year
            state: State FIPS code
            sample: "1" for 1-year, "5" for 5-year
            
        Returns:
            Dictionary with household and person dataframes
        """
        logger.info(f"Fetching PUMS {year} data for state {state}...")
        
        # PUMS data is large - typically downloaded as CSV files
        # This is a placeholder - in practice, download from:
        # https://www2.census.gov/programs-surveys/acs/data/pums/
        
        logger.warning("PUMS data must be downloaded manually from Census website")
        logger.info("Visit: https://www2.census.gov/programs-surveys/acs/data/pums/")
        
        return {
            'households': pd.DataFrame(),
            'persons': pd.DataFrame()
        }
    
    def create_control_totals(self, 
                              acs_data: pd.DataFrame,
                              output_file: str = 'data/controls/control_totals.csv'):
        """
        Create control totals from ACS data for population synthesis
        
        Args:
            acs_data: ACS data DataFrame
            output_file: Output file path
        """
        logger.info("Creating control totals...")
        
        # Process ACS data into control totals
        # This would map ACS variables to PopulationSim control categories
        
        controls = acs_data.copy()
        controls.to_csv(output_file, index=False)
        
        logger.info(f"Control totals saved to {output_file}")
        return controls


# Example variable codes for reference
COMMON_ACS_VARIABLES = {
    # Population
    'B01001_001E': 'Total population',
    'B01001_002E': 'Male population',
    'B01001_026E': 'Female population',
    
    # Households
    'B11001_001E': 'Total households',
    'B11016_010E': 'Household size 1',
    'B11016_011E': 'Household size 2',
    'B11016_012E': 'Household size 3',
    'B11016_013E': 'Household size 4+',
    
    # Income
    'B19013_001E': 'Median household income',
    'B19001_002E': 'Income less than $10,000',
    'B19001_013E': 'Income $100,000 to $124,999',
    
    # Workers
    'B08202_002E': 'No vehicle available',
    'B08202_003E': '1 vehicle available',
    'B08202_004E': '2 vehicles available',
    'B08202_005E': '3+ vehicles available',
    
    # Age
    'B01001_003E': 'Male under 5 years',
    'B01001_020E': 'Male 60 to 64 years',
}


if __name__ == "__main__":
    # Example usage
    fetcher = CensusDataFetcher()
    
    # Note: You'll need an API key for extensive use
    # Get one at: https://api.census.gov/data/key_signup.html
    
    print("Census Data Fetcher")
    print("===================")
    print("To use this tool, you need a Census API key")
    print("Get one at: https://api.census.gov/data/key_signup.html")
    print()
    print("Common ACS Variables:")
    for code, desc in list(COMMON_ACS_VARIABLES.items())[:5]:
        print(f"  {code}: {desc}")

