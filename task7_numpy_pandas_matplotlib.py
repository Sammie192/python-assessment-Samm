"""
Task 7: Scientific Modules - NumPy, Pandas & Matplotlib
File: task7_numpy_pandas_matplotlib.py
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def main():
    # ---------------------------------------------------------
    # b. NumPy: 1D array, mean, sum, and reshape (2x5)
    # ---------------------------------------------------------
    print("=== PART B: NUMPY ARRAY OPERATIONS ===")
    arr_1d = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
    print("1D Array:", arr_1d)
    print("Mean of Array:", arr_1d.mean())
    print("Sum of Array:", arr_1d.sum())

    arr_2x5 = arr_1d.reshape(2, 5)
    print("\nReshaped 2x5 Array:\n", arr_2x5)
    print("-" * 45)

    # ---------------------------------------------------------
    # c. NumPy: Element-wise arithmetic (+, -, *, /)
    # ---------------------------------------------------------
    print("=== PART C: NUMPY ARITHMETIC ===")
    array_a = np.array([10, 20, 30, 40])
    array_b = np.array([2, 4, 5, 8])

    print("Array A:          ", array_a)
    print("Array B:          ", array_b)
    print("Addition (A + B): ", array_a + array_b)
    print("Sub (A - B):      ", array_a - array_b)
    print("Mult (A * B):     ", array_a * array_b)
    print("Div (A / B):      ", array_a / array_b)
    print("-" * 45)

    # ---------------------------------------------------------
    # d. Pandas: DataFrame creation (4 columns, 5 rows)
    # ---------------------------------------------------------
    print("=== PART D: PANDAS DATAFRAME ===")
    student_data = {
        "Name": ["Samuel", "Jane", "John", "Alice", "Bob"],
        "Age": [21, 22, 20, 23, 21],
        "Department": ["Computer Science", "IT", "Computer Science", "BBIT", "IT"],
        "Marks": [85, 45, 72, 38, 90]
    }
    df = pd.DataFrame(student_data)
    print("Student DataFrame:\n", df)
    print("-" * 45)

    # ---------------------------------------------------------
    # e. Pandas: Filter rows where Marks > 50
    # ---------------------------------------------------------
    print("=== PART E: FILTERED DATAFRAME (Marks > 50) ===")
    filtered_df = df[df["Marks"] > 50]
    print(filtered_df)
    print("-" * 45)

    # ---------------------------------------------------------
    # f. Matplotlib: Bar Chart (Names vs Marks)
    # ---------------------------------------------------------
    plt.figure(figsize=(7, 4))
    plt.bar(df["Name"], df["Marks"], color="royalblue", edgecolor="black")
    plt.title("Student Performance - Marks")
    plt.xlabel("Student Name")
    plt.ylabel("Marks")
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.tight_layout()
    plt.show()

    # ---------------------------------------------------------
    # g. Matplotlib: Line Graph (Trend) & Save as PNG
    # ---------------------------------------------------------
    weeks = ["Week 1", "Week 2", "Week 3", "Week 4", "Week 5"]
    hours_studied = [10, 14, 18, 22, 25]

    plt.figure(figsize=(7, 4))
    plt.plot(weeks, hours_studied, marker="o", color="green", linewidth=2)
    plt.title("Weekly Study Hours Trend")
    plt.xlabel("Weeks")
    plt.ylabel("Hours Studied")
    plt.grid(True)
    plt.tight_layout()
    
    # Save chart as PNG image file
    plt.savefig("trend_plot.png")
    print("Plot successfully saved as 'trend_plot.png'.")


if __name__ == "__main__":
    main()