# Fashion ETL Project

## Project Description
This project demonstrates a simple ETL (Extract, Transform, Load) pipeline using Python and SQLite. 
The pipeline extracts fashion product price data from a CSV file, transforms it for analysis, 
and loads it into a SQLite database with a small Data Warehouse structure.

## ETL Steps
1. **Extract**: Load data from `fashion_prices.csv`.
2. **Transform**:
   - Convert `date` column to datetime
   - Add `month` and `year` columns
   - Calculate `price_change` for each product
   - Add `ingested_at` timestamp
3. **Load**: Insert transformed data into SQLite tables:
   - `product_dimension` (product_id, product_name)
   - `price_fact` (product_id, date, price, price_change, month, year, ingested_at)
4. **Insights**: Generate:
   - `insights_avg_price.csv` → Average price per product
   - `insights_price_drop.csv` → Products with biggest price drop

## Database Schema

### Product Dimension
| Column      | Description              |
|------------|--------------------------|
| product_id | Unique product ID         |
| product_name | Name of the product      |

### Price Fact
| Column      | Description                        |
|------------|------------------------------------|
| product_id | Links to product_dimension          |
| date       | Date of the price                   |
| price      | Product price                        |
| price_change | Change in price from previous month |
| month      | Month extracted from date           |
| year       | Year extracted from date            |
| ingested_at | Timestamp when data was loaded      |

## Usage
1. Run the ETL pipeline:
```bash
python scripts/etl_pipeline.py
