# 8th-Order Ultra-Magic Square
analysis of 8th-order magic squares
This repository contains Python programs and CSV files related to the analysis of 8th-order magic squares and ultra-magic squares.
Python Programs
1. Magic Square Line Sum Calculation Program This program calculates the sum, sum of squares, and sum of cubes for each row, column, and diagonal of an 8th-order magic square.
	•	It reads CSV files: unique_submatrices (1) to (4).
	•	It displays the sum, sum of squares, and sum of cubes for each line.
2. 8th-Order Ultra-Magic Square Checker This program determines whether an 8th-order magic square is an ultra-magic square by checking its powers using matrix multiplication.
	•	It reads CSV files: unique_submatrices (1) to (4).
	•	It identifies and displays any ultra-magic squares of index 2 found.
CSV Files
1. unique_submatrices (1) This file contains 64 8x8 submatrices embedded in a 16x16 extended matrix created by concatenating four 8th-order ultra-magic squares.
	•	Each row of the CSV file contains 64 numbers as an array. These numbers, when folded into 8x8 matrices, form magic squares.
2. unique_submatrices (2) This file contains 64 magic squares, which are the magic squares from unique_submatrices (1) rotated by 90 degrees.
3. unique_submatrices (3) This file contains 64 magic squares, which are the magic squares from unique_submatrices (1) rotated by 180 degrees.
4. unique_submatrices (4) This file contains 64 magic squares, which are the magic squares from unique_submatrices (1) rotated by 270 degrees.