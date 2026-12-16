import csv

def get_data(filename, fields) -> list[dict]:
    data = []
    try:
        with open(filename, 'r', newline='') as file:
            csvReader = csv.DictReader(file, fields)
            for row in csvReader:
                data.append(row)
    except FileNotFoundError:
        with open(filename, 'w') as file:
            pass

    return data

def put_data(filename, fields, data):
    try:
        with open(filename, 'w', newline = '') as file:
            csvWriter = csv.DictWriter(file, fields)
            csvWriter.writerows(data)
    except Exception as e:
        return f"An error has occured: {e}"
    