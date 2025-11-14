data = []

while True:

    print("\n Welcome to the Data Analyzer and Transformer Program\n")

    print("Main Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Returning Multiple Values)")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = list(map(int, input("Enter data for 1d array (separated by spaces): ").split()))
        print("Data entered successfully!")
    
    elif choice == 2:
        if data:
            print("Data Summary:")
            print(f"Total Elements: {len(data)}")
            print(f"Max: {max(data)}")
            print(f"Min: {min(data)}")
            print(f"Sum of all Values: {sum(data)}")
            print(f"Average: {sum(data)/len(data)}")
        else:
            print("No data available. Please input data first.")

    elif choice == 3:
        def factorial(n):
            if n == 0 or n == 1:
                return 1
            else:
                return n * factorial(n - 1)

        num = int(input("Enter a number to calculate its factorial: "))
        print(f"Factorial of {num} is {factorial(num)}")

    elif choice == 4:
        if data:
            threshold = int(input("Enter threshold value to filter out data above this value: "))
            filter_data = list(filter(lambda x: x > threshold, data))
            print(f"Filtered data values (greater than {threshold}): {filter_data}")
        else:
            print("No data available. Please input data first.")
    
    elif choice == 5:   
        print("Choose sorting option:")
        choice = int(input("1. Ascending\n2. Descending\nEnter your choice: "))
        if choice == 1:
            data.sort()
            print("Sorted Data in Ascending order.")
        elif choice == 2:
            data.sort(reverse=True)
            print("Sorted Data in Descending order.")
            print(data)
        else:
            print("Invalid choice.")
        
    elif choice == 6:
        print("Dataset Statistics:")
        print(f"Min: {min(data)}")
        print(f"Max: {max(data)}")
        print(f"Sum of all Values: {sum(data)}")
        print(f"Average: {sum(data)/len(data)}")
    
    elif choice == 7:
        print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
        break
    
    else:
        print("Invalid choice. Please try again.")