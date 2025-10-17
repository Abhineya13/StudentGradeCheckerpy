

def main():
    print("=== Student Grade Checker ===")
    name = input("Enter student name: ")
    marks = int(input("Enter marks (0–100): "))

    passed = marks >= 40

    print("\n--- Result ---")
    print(f"Name: {name}")
    print(f"Marks: {marks}")
    if passed:
        print("Result: Passed")
    else:
        print("Result: Failed")

if __name__ == "__main__":
    main()
