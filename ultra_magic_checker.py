
import numpy as np
import csv

def is_constant_matrix(matrix):
    """
    Checks if a matrix is a constant matrix (all elements are equal).
    """
    return np.all(matrix == matrix.flat[0])

def check_ultra_magic_square(input_csv_file):
    """
    Reads 8x8 magic squares from a CSV file, checks if they are
    ultra-magic squares of index 2 or 3, and prints the results,
    including the matrix itself if it's an ultra-magic square of index 2.
    """
    try:
        with open(input_csv_file, 'r', newline='') as f:
            reader = csv.reader(f)
            magic_squares_data = list(reader)
    except FileNotFoundError:
        print(f"Error: The file '{input_csv_file}' was not found.")
        return

    print(f"--- Starting check for file: '{input_csv_file}' ---")
    total_magic_squares = len(magic_squares_data)
    print(f"Read {total_magic_squares} 8x8 magic squares.\n")

    ultra_magic_square_count = {"index_2": 0, "index_3": 0, "other": 0}
    
    for i, row in enumerate(magic_squares_data):
        try:
            numbers = np.array([int(num) for num in row])
            magic_square = numbers.reshape(8, 8)
            
            square_product = np.dot(magic_square, magic_square)
            if is_constant_matrix(square_product):
                print(f"**Found**: File '{input_csv_file}', magic square {i + 1} is an ultra-magic square of index 2.")
                print("Original Magic Square:")
                print(magic_square)
                print(f"Constant value of the product matrix: {square_product.flat[0]}")
                print("-" * 30)
                ultra_magic_square_count["index_2"] += 1
                continue
            
            cube_product = np.dot(square_product, magic_square)
            if is_constant_matrix(cube_product):
                ultra_magic_square_count["index_3"] += 1
                continue

            ultra_magic_square_count["other"] += 1

        except (ValueError, IndexError):
            print(f"Warning: The data format in file '{input_csv_file}', row {i + 1} is invalid.")
            continue

    print("\n--- Summary of Results ---")
    print(f"File: {input_csv_file}")
    print(f"Ultra-magic squares of index 2: {ultra_magic_square_count['index_2']} found")
    print(f"Ultra-magic squares of index 3: {ultra_magic_square_count['index_3']} found")
    print(f"Other magic squares: {ultra_magic_square_count['other']} found")
    print("-" * 30)


if __name__ == '__main__':
    files_to_check = [
        'unique_submatrices (1).csv',
        'unique_submatrices (2).csv',
        'unique_submatrices (3).csv',
        'unique_submatrices (4).csv'
    ]
    
    for file_name in files_to_check:
        check_ultra_magic_square(file_name)
