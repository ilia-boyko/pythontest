import csv
import argparse
from tabulate import tabulate


def load_data(files=[]):
    if files is None:
        files = []
    loaded_data = []
    for filename in files:
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)
            column_names = next(reader)
            for row in reader:
                data_row = {}
                for i in range(0, len(row)):
                    data_row[column_names[i]] = row[i]
                loaded_data.append(data_row)
    return loaded_data


def report_performance(data):
    performance_dict = {}
    for elem in data:
        if elem['position'] not in performance_dict:
            performance_dict[elem['position']] = 0
    for key in performance_dict:
        count = 0
        summ = 0.0
        for elem in data:
            if elem['position'] == key:
                summ += float(elem['performance'])
                count += 1
        performance_dict[key] = summ / count
    sorted_dict = sorted(performance_dict.items(), key=lambda item: item[1], reverse=True)
    print(tabulate(sorted_dict, headers=['position', 'performance']))


parser = argparse.ArgumentParser()
parser.add_argument('--files', nargs='+')
parser.add_argument('--report')
args = parser.parse_args()
file_list = args.files
report_name = args.report

data_rows = load_data(file_list)
if report_name == "performance":
    report_performance(data_rows)
