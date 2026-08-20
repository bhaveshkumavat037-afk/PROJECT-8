import numpy as np

current_array = None

def create_array():
    global current_array
    print("\nArray Creation:")
    print("Select the type of array to create:")
    print("1. 1D Array")
    print("2. 2D Array")
    print("3. 3D Array")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        elements = list(map(float, input("Enter elements separated by space: ").split()))
        current_array = np.array(elements)
        print("\nArray created successfully:")
        print(current_array)
        
    elif choice == '2':
        rows = int(input("\nEnter the number of rows: "))
        cols = int(input("Enter the number of columns: "))
        total_elements = rows * cols
        
        elements = input(f"Enter {total_elements} elements for the array separated by space: ").split()
        
        if len(elements) != total_elements:
            print(f"\nError: Expected {total_elements} elements, but got {len(elements)}.")
            return
            
        elements = [float(x) for x in elements]
        current_array = np.array(elements).reshape((rows, cols))
        
        print("\nArray created successfully:")
        print(current_array)
        
    elif choice == '3':
        d1 = int(input("\nEnter size for dimension 1: "))
        d2 = int(input("Enter size for dimension 2: "))
        d3 = int(input("Enter size for dimension 3: "))
        total_elements = d1 * d2 * d3
        
        elements = input(f"Enter {total_elements} elements separated by space: ").split()
        
        if len(elements) != total_elements:
            print(f"\nError: Expected {total_elements} elements.")
            return
            
        elements = [float(x) for x in elements]
        current_array = np.array(elements).reshape((d1, d2, d3))
        
        print("\nArray created successfully:")
        print(current_array)
    else:
        print("Invalid choice!")

def mathematical_operations():
    global current_array
    if current_array is None:
        print("\nPlease create an array first!")
        return
    
    print("\nMathematical Operations:")
    print("1. Add a scalar")
    print("2. Subtract a scalar")
    print("3. Multiply by a scalar")
    print("4. Divide by a scalar")
    print("5. Square root")
    
    choice = input("Enter choice: ")
    if choice == '1':
        val = float(input("Enter value to add: "))
        print("\nResult:\n", current_array + val)
    elif choice == '2':
        val = float(input("Enter value to subtract: "))
        print("\nResult:\n", current_array - val)
    elif choice == '3':
        val = float(input("Enter value to multiply: "))
        print("\nResult:\n", current_array * val)
    elif choice == '4':
        val = float(input("Enter value to divide: "))
        print("\nResult:\n", current_array / val)
    elif choice == '5':
        print("\nResult:\n", np.sqrt(current_array))

def combine_or_split():
    if current_array is None:
        print("\nPlease create an array first!")
        return
    print("\nCombine/Split operations can be customized here based on requirements.")

def search_sort_filter():
    global current_array
    if current_array is None:
        print("\nPlease create an array first!")
        return
    
    print("\nSearch, Sort, or Filter:")
    print("1. Sort Array")
    print("2. Filter elements greater than a value")
    
    choice = input("Enter choice: ")
    if choice == '1':
        print("\nSorted Array:\n", np.sort(current_array, axis=None))
    elif choice == '2':
        val = float(input("Enter condition value (e.g., > x): "))
        print("\nFiltered Array:\n", current_array[current_array > val])

def compute_aggregates():
    global current_array
    if current_array is None:
        print("\nPlease create an array first!")
        return
    
    print("\nAggregates and Statistics:")
    print(f"Sum: {np.sum(current_array)}")
    print(f"Mean: {np.mean(current_array)}")
    print(f"Min: {np.min(current_array)}")
    print(f"Max: {np.max(current_array)}")
    print(f"Standard Deviation: {np.std(current_array)}")

def main():
    while True:
        print("\nWelcome to the NumPy Analyzer!")
        print("====================================")
        print("Choose an option:")
        print("1. Create a Numpy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays")
        print("5. Compute Aggregates and Statistics")
        print("6. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            create_array()
        elif choice == '2':
            mathematical_operations()
        elif choice == '3':
            combine_or_split()
        elif choice == '4':
            search_sort_filter()
        elif choice == '5':
            compute_aggregates()
        elif choice == '6':
            print("\nExiting program...")
            break
        else:
            print("\nInvalid choice, try again.")

if _name_ == "_main_":
    main()
