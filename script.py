import csv

def process_data(file_path):
    print(f"Processing data from {file_path}...")
    try:
        with open(file_path, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                print(f"User {row['id']}: {row['first_name']} {row['last_name']} - {row['department']}")
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")

if __name__ == "__main__":
    process_data('data.csv')
