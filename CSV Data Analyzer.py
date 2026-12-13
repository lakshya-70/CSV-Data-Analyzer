#77th github project --> CSV Data Analyzer
print('----------CSV Data Analyzer----------')
import csv
import statistics


def main():
    print("CSV DATA ANALYZER")
    
    filename = input("Enter CSV file name (e.g., data.csv): ").strip()
    
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
    except FileNotFoundError:
        print(f"Error: Could not find '{filename}'.")
        return
        
    if not rows:
        print("The CSV file is empty.")
        return

    print(f"\nColumns found: {', '.join(rows[0].keys())}")
    column = input("Enter column name to analyze: ").strip()

    if column not in rows[0]:
        print("Error: That column does not exist.")
        return

    values = []
    for row in rows:
        try:
            val = float(row[column])
            values.append(val)
        except ValueError:
            pass
            
    if not values:
        print(f"Error: No numeric data found in column '{column}'.")
        return

    print(f"\n--- Analysis for '{column}' ---")
    print(f"Total rows:  {len(rows)}")
    print(f"Valid nums:  {len(values)}")
    print(f"Sum:         {sum(values):.2f}")
    print(f"Average:     {statistics.mean(values):.2f}")
    print(f"Minimum:     {min(values):.2f}")
    print(f"Maximum:     {max(values):.2f}")

main()