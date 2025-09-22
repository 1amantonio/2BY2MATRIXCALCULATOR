import numpy as np

def get_matrix(name):
    print(f"Enter 4 numbers for matrix {name} (row by row):")
    nums = []
    for i in range(4):  # collect 4 numbers
        nums.append(float(input(f"Element {i + 1}: ")))
    return np.array(nums).reshape(2, 2)  # return after the loop

# get both matrices outside the function
A = get_matrix("A")
B = get_matrix("B")

print("""
Choose operation:
1. Add (A + B)
2. Elementwise multiply (A * B)
3. Matrix product (A @ B)
""")

choice = input("Enter choice: ")

if choice == "1":
    print("A + B =\n", A + B)
elif choice == "2":
    print("A * B (elementwise) =\n", A * B)
elif choice == "3":
    print("A @ B (matrix product) =\n", A @ B)
else:
    print("Invalid choice.")
