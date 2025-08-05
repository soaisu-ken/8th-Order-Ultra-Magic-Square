
import numpy as np
import csv

def calculate_and_print_sums(magic_square, line_type, line_index):
    if line_type == 'Row':
        line = magic_square[line_index, :]
    elif line_type == 'Column':
        line = magic_square[:, line_index]
    elif line_type == 'Diagonal':
        if line_index == 0:
            line = np.diag(magic_square)
        else:
            line = np.diag(np.fliplr(magic_square))
    else:
        return
    sum_1 = np.sum(line)
    sum_2 = np.sum(line**2)
    sum_3 = np.sum(line**3)
    print(f"{line_type} {line_index + 1}:")
    print(f"  Sum of 1st powers: {sum_1}")
    print(f"  Sum of 2nd powers: {sum_2}")
    print(f"  Sum of 3rd powers: {sum_3}")

def check_magic_square_sums(input_csv_file):
    try:
        with open(input_csv_file, 'r', newline='') as f:
            reader = csv.reader(f)
            magic_squares_data = list(reader)
    except FileNotFoundError:
        print(f"Error: The file '{input_csv_file}' was not found.")
        return
    total_magic_squares = len(magic_squares_data)
    print(f"Read {total_magic_squares} 8x8 magic squares from file '{input_csv_file}'.\n")
    for i, row in enumerate(magic_squares_data):
        try:
            numbers = np.array([int(num) for num in row])
            magic_square = numbers.reshape(8, 8)
            print(f"--- Starting line sum calculation for magic square {i + 1} ---")
            for r in range(8):
                calculate_and_print_sums(magic_square, 'Row', r)
            for c in range(8):
                calculate_and_print_sums(magic_square, 'Column', c)
            calculate_and_print_sums(magic_square, 'Diagonal', 0)
            calculate_and_print_sums(magic_square, 'Diagonal', 1)
            print("-" * 50)
        except (ValueError, IndexError):
            print(f"Warning: The data format in file '{input_csv_file}', row {i + 1} is invalid.")
            print("-" * 50)
            continue

if __name__ == '__main__':
    files_to_check = [
        'unique_submatrices (1).csv',
        'unique_submatrices (2).csv',
        'unique_submatrices (3).csv',
        'unique_submatrices (4).csv'
    ]
    for file_name in files_to_check:
        check_magic_square_sums(file_name)
