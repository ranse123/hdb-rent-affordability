# Dataset declaration

Every dataset used in this project. Files are in `data/raw/` exactly as downloaded (only renamed to be readable).

| # | Dataset | File in `data/raw/` | Source / publisher | Link | Accessed | Licence |
|---|---|---|---|---|---|---|
| 1 | Renting Out of Flats from Jan 2021 | `RentingOutofFlatsfromJan2021.csv` | Housing & Development Board (HDB), via data.gov.sg | https://data.gov.sg/datasets?query=renting+out+of+flats | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| 2 | Median Rent by Town and Flat Type | `MedianRentbyTownandFlatType.csv` | HDB, via data.gov.sg | https://data.gov.sg/datasets?query=median+rent+by+town+and+flat+type | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| 3 | HDB Property Information | `HDBPropertyInformation.csv` | HDB, via data.gov.sg | https://data.gov.sg/dataset/hdb-property-information | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| 4 | Occupational Wages 2025, Table 3: Median monthly basic and gross wages of full-time resident employees in common occupations by age | `MOM_Wages2025_Table3_ByAge.xlsx` | Manpower Research & Statistics Department, Ministry of Manpower (MOM) | https://stats.mom.gov.sg/publications/statistical-tables-income/ | 14 Dec 2026 | MOM website terms of use (free to use with attribution to MOM) |
| 5 | Occupational Wages 2025, Table 4: Median, 25th and 75th percentiles of monthly basic and gross wages by industry | `MOM_Wages2025_Table4_Percentiles.xlsx` | Manpower Research & Statistics Department, MOM | https://stats.mom.gov.sg/publications/statistical-tables-income/ | 14 Dec 2026 | MOM website terms of use (free to use with attribution to MOM) |
| 6 | Employed residents aged 15 and over by gross monthly income from work (excl. employer CPF), age and sex, 2010-2025 | `SingStat_IncomeBands_AgeSex_2010_2025.csv` | Department of Statistics Singapore (SingStat) / MOM Labour Force Survey, via data.gov.sg | https://data.gov.sg/datasets?query=gross+monthly+income+from+work+age+sex | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| 7 | Private residential median rentals by project (non-landed), 2025 Q4 | `URA_PrivateNonLandedRentals_2025Q4.csv` | Urban Redevelopment Authority (URA) | https://www.ura.gov.sg/property-market-information/pmiResidentialRentalSearch | 14 Dec 2026 | URA website terms of use (free to use with attribution to URA) |
| 8 | Private Residential Property Rental Index (base 2009 Q1 = 100) | `URA_PrivateResidentialRentalIndex.csv` | URA, via data.gov.sg | https://data.gov.sg/datasets?query=private+residential+rental+index | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| 9 | LTA MRT Station Exit (GeoJSON) | `LTAMRTStationExitGEOJSON.geojson` | Land Transport Authority (LTA), via data.gov.sg | https://data.gov.sg/datasets?query=LTA+MRT+station+exit | 14 Dec 2026 | Singapore Open Data Licence v1.0 |
| 10 | HDB3D: 3D city model of HDB buildings (used for block coordinates only) | `data/external/hdb_block_coords.csv` (extracted) | NUS Urban Analytics Lab (built from HDB, OpenStreetMap and OneMap data) | https://github.com/ualsg/hdb3d-data | 17 Dec 2026 | MIT Licence. Attribution requested: NUS Urban Analytics Lab, HDB Singapore, OpenStreetMap contributors, OneMap. Biljecki F (2020), doi:10.5194/isprs-annals-vi-4-w1-2020-37-2020 |

## Context figures quoted in the problem statement

| Figure | Source | Link |
|---|---|---|
| 58,698 active cases of flats rented out as at 31 Mar 2026 | HDB Key Statistics, Annual Report | https://www.hdb.gov.sg/-/media/hdb-pulse/reports/annual-reports-and-financial-statements/HDB-KeyStats-2025.pdf |
| Private rents +1.9% in 2025 | URA press release | https://www.ura.gov.sg/news/media/pr26-05/ |
| Private rents +1.3% in Q3 2026 | URA press release | https://www.ura.gov.sg/news/media/pr26-73/ |

## Optional / not used in the final run

| Service | Used for | Link | Licence |
|---|---|---|---|
| OneMap Search API (Singapore Land Authority) | Optional geocoding top-up in notebook 02 (switched off by default) | https://www.onemap.gov.sg/apidocs/ | OneMap Terms of Use (Singapore Open Data Licence for data) |
| CARTO Positron basemap tiles | Background map in the dashboard | https://carto.com/basemaps | © OpenStreetMap contributors, © CARTO |
