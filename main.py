"""
Main entry point for Password Generator - task 1.2
"""
from password_generator import PasswordGenerator
from utils import PasswordValidator
import sys


def main():
    """
    Main execution function
    """
    
    # step 1: get password length
    try:
        length = int(input("\nEnter password length: "))
        
        # Validate length
        if length < 4:
            print("Error: Password must be at least 4 characters")
            print("(Need at least 1 from each category)")
            sys.exit(1)
        
        if length > 8:
            print("Warning: Large lengths may take a lot of time")
            confirm = input("Continue? (y/n): ")
            if confirm.lower() != 'y':
                sys.exit(0)
    
    except ValueError:
        print("Error: Please enter a valid integer")
        sys.exit(1)
    
    
    # step 2: generate passwords
    print(f"\nGenerating all valid passwords of length {length}...")
    
    generator = PasswordGenerator()
    passwords = generator.generate_all_passwords(length)
    
    print(f"Generated {len(passwords)} valid passwords")

    if len(passwords) == 0:
        print("No valid passwords found for this length")
        sys.exit(0)
    
    
    # step 3: save to file
    print("\nSaving passwords to file...")
    
    output_file = f"passwords_length_{length}.txt"
    generator.save_to_file(output_file)
    
    print(f"Saved to {output_file}")
    
    
    # step 4: display summary
    print("\nSummary:")
    print("=" * 60)
    generator.print_summary()
    
    
    # show first few passwords as preview
    print("First 10 passwords:")
    for i, pwd in enumerate(passwords[:10], 1):
        print(f"{i} {pwd}")
    
    if len(passwords) > 10:
        print(f"... (See {output_file} for complete list)")


def test_mode():
    """
    Test mode to validate algorithm correctness
    """
    print("Running tests...\n")
    
    # test with length 4 - easy to verify
    generator = PasswordGenerator()
    passwords = generator.generate_all_passwords(4)
    
    # validate all generated passwords
    validator = PasswordValidator()
    
    all_valid = True
    for pwd in passwords:
        is_valid, error = validator.validate_password(pwd)
        if not is_valid:
            print(f"Invalid password found: {pwd} - {error}")
            all_valid = False
    
    if all_valid:
        print(f"All {len(passwords)} passwords are valid!")
    else:
        print("Some passwords failed validation")
    
    # check for duplicates
    if len(passwords) == len(set(passwords)):
        print("No duplicate passwords")
    else:
        print("Duplicate passwords found")


def interactive_mode():
    """
    Interactive mode for testing multiple lengths
    """
    generator = PasswordGenerator()
    
    while True:
        print("Options:")
        print("1. Generate passwords")
        print("2. View statistics")
        print("3. Exit")
        
        choice = input("\nChoose option: ")
        
        if choice == '1':
            try:
                length = int(input("Enter password length: "))
                generator.clear_results()
                print(f"\nGenerating all valid passwords of length {length}...")
                generator.generate_all_passwords(length)
                generator.save_to_file(f"passwords_length_{length}.txt")
                generator.print_summary()
            except ValueError:
                print("Invalid input")
        
        elif choice == '2':
            stats = generator.get_stats()
            print("\nStatistics:")
            for key, value in stats.items():
                print(f"  {key}: {value}")
        
        elif choice == '3':
            break
        
        else:
            print("Invalid option")


if __name__ == "__main__":
    # check for command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            test_mode()
        elif sys.argv[1] == "--interactive":
            interactive_mode()
        else:
            print("Usage: python main.py [--test|--interactive]")
    else:
        # normal mode
        main()