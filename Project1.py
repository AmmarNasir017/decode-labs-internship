def check_password_strength(password: str) -> str:

    if len(password) < 8:
        return "Weak (Failed length criteria: Less than 8 characters)"
    
    has_upper = any(char.isupper() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(not char.isalnum() for char in password)
    
    met_criteria = sum([has_upper, has_digit, has_symbol])
    
    if met_criteria == 3:
        return "Strong"
    elif met_criteria == 2:
        return "Medium"
    else:
        return "Weak"

if __name__ == "__main__":
    print("--- DecodeLabs Password Strength Checker ---")
    
    test_passwords = [
        "abc12",        
        "password123",  
        "Password123",  
        "P@ssword123"  
    ]
    
    for pwd in test_passwords:
        result = check_password_strength(pwd)
        print(f"Password: {pwd:<15} -> Result: {result}")