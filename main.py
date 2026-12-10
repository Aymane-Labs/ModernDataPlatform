from modern_data_platform.ingestion.csv_reader import read_csv
file_path = "data/raw/sales.csv"
sales_data = read_csv(file_path)
print(sales_data)
