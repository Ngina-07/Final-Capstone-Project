
# Nairobi Real Estate Market Intelligence

### An Exploratory Analysis of Property Prices, Neighbourhoods and Housing Characteristics in Nairobi, Kenya

## Project Overview

This Data Analytics capstone project explores Nairobi's residential real estate market using advertised property selling prices.

The project investigates how location, property size, number of bedrooms and property type influence advertised prices, providing useful insights for property buyers, investors, developers and real estate agencies.

## Research Objectives

1. Identify neighbourhoods with the highest and lowest average advertised property prices.
2. Examine how advertised property prices vary across neighbourhoods.
3. Investigate the relationship between property size and advertised selling price.
4. Analyse the relationship between the number of bedrooms and property prices.
5. Identify property types with the highest advertised selling prices.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Microsoft Excel
- Tableau
- Visual Studio Code
- Git and GitHub

## Dataset

- Original records: 420
- Cleaned records: 418
- Neighbourhoods: 15
- Property types: Apartments, Houses and Townhouses
- Currency: Kenyan Shillings (KES)

Data source:
https://github.com/JoMatata/nairobi-house-prices

## Data Cleaning and Preparation

- Removed two duplicate records.
- Identified missing values.
- Standardised data formats.
- Reviewed unusual property size values.
- Excluded five unverified size observations from the property size analysis only.
- Prepared the cleaned dataset for Python and Tableau analysis.

## Key Performance Indicators

| Indicator | Result |
|---|---:|
| Total property listings | 418 |
| Total neighbourhoods | 15 |
| Average advertised price | KSh 18.37 million |
| Median advertised price | KSh 13.00 million |

## Key Findings

- Lavington recorded the highest average advertised property price.
- Lower Kabete recorded the lowest average advertised property price.
- Properties with more bedrooms generally recorded higher average prices.
- Townhouses recorded the highest average advertised price among the three property types.
- Apartments represented the majority of property listings.
- Neighbourhood sample sizes varied considerably.

## Tableau Dashboard

The interactive Tableau dashboard includes:

- Four key performance indicators.
- Five analytical visualisations.
- Three interactive filters.
- Neighbourhood price comparisons.
- Property size and price analysis.
- Bedroom and property type comparisons.

The packaged Tableau workbook is available in the Tableau folder.

## Project Structure

```text
Nairobi-Real-Estate-Analysis/
├── Data/
├── notebooks/
├── Reports/
├── Scripts/
├── Tableau/
├── Visualisations/
├── .gitignore
└── README.md
```

## Recommendations

- Buyers should compare properties across neighbourhoods before making purchasing decisions.
- Investors should consider location, property characteristics and listing coverage.
- Real estate agencies should use comparable property characteristics when developing pricing strategies.
- Future research should incorporate more balanced neighbourhood samples and verified transaction prices.

## Research Limitations

- The dataset contains advertised selling prices rather than completed transaction prices.
- Some neighbourhoods have limited property listings.
- Apartments dominate the dataset.
- Some property characteristics contain missing values.
- The findings describe the available sample and should not be treated as definitive market valuations.

## Conclusion

This project demonstrates how data analytics and interactive visualisation can support informed decision-making within Nairobi's residential real estate market.

## Project Deliverables

- Cleaned dataset
- Python analysis scripts
- Exploratory data visualisations
- Interactive Tableau dashboard
- Final capstone report
- PowerPoint defence presentation

## Author

Gloria Ngina

Data Analytics Capstone Project

December 2026


Our dataset can answer all five research questions using the following columns:

1. **Highest and lowest average property prices by neighbourhood:** `location`, `price_kes`
2. **Property price variations across neighbourhoods:** `location`, `price_kes`
3. **Relationship between property size and selling price:** `size_sqft`, `price_kes`
4. **Relationship between bedrooms and property prices:** `bedrooms`, `price_kes`
5. **Property types with the highest advertised selling prices:** `property_type`, `price_kes`

