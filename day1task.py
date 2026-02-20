def is_valid_triangle(a: int, b: int, c: int) -> bool:
    # Check for non-positive sides
    if a <= 0 or b <= 0 or c <= 0:
        return False
    
    # Check triangle inequality
    if (a + b > c) and (a + c > b) and (b + c > a):
        return True
    return False

if __name__ == "__main__":
    # Get user input
    a = int(input("Enter side A: "))
    b = int(input("Enter side B: "))
    c = int(input("Enter side C: "))
    
    # Call function and print result
    if is_valid_triangle(a, b, c):
        print("VALID")
    else:
        print("INVALID")