#!/usr/bin/env python3
# Created By: Maeva Tchuenga
# Date: 11, 02 2026
# Create a program that calculates the area of a triangle.
def Calculate_Area(base, height):
    # Get user input for base and height
    base = input("Enter the base of the triangle: ")
    height = input("Enter the height of the triangle: ")

    try:
        base_float = float(base)
        height_float = float(height)
        if base_float < 0 or height_float < 0:
            raise ValueError("Base and height must be non-negative numbers.")
        else:
            # Calculate the area
            area = (base_float * height_float) / 2
            print(f"The area of the triangle is: {area} Cm²")
    except ValueError as e:
        print(f"Error: {e}")
        return None


if __name__ == "__main__":
    Calculate_Area(5.25, 10.5)  # Example values for base and height
