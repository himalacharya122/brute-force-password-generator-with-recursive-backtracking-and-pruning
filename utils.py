class PasswordValidator:
    """
    Class to validate individual passwords
    Used for testing
    """
    
    def __init__(self):
        """Initialize validator with character sets"""

        self.capitals = set(['A', 'B', 'C', 'D', 'E'])
        self.lowercase = set(['a', 'b', 'c', 'd', 'e'])
        self.digits = set(['1', '2', '3', '4', '5'])
        self.symbols = set(['$', '&', '%'])
    
    
    def validate_password(self, password):
        """
        Validate if a password meets all pre-defined rules

        Time: O(L) where L = password length
        
        Returns:
            is_valid, error_message
        """
        if not password:
            return False, "Password cannot be empty"
        
        # check rule 2 first
        if not self._check_starts_with_letter(password):
            return False, "Must start with a letter (A-E or a-e)"
        
        # rule 3: max 2 capital letters
        if not self._check_capitals(password):
            return False, "Contains more than 2 capital letters"

        # rule 4: max 2 Symbols
        if not self._check_symbols(password):
            return False, "Contains more than 2 special symbols"

        # rule 1: one from each category
        if not self._check_all_categories(password):
            return False, "Missing at least one required category (Capital, Lowercase, Digit, or Symbol)"

        return True, "Valid"
    
    # private method
    def _check_all_categories(self, password):        
        # using any() with a generator expression is memory efficient
        has_capitals = any(char in self.capitals for char in password)
        has_lowercase = any(char in self.lowercase for char in password)
        has_digits = any(char in self.digits for char in password)
        has_symbols = any(char in self.symbols for char in password)
        
        return has_capitals and has_lowercase and has_digits and has_symbols
    
    # private method
    def _check_starts_with_letter(self, password):
        first_char = password[0]
        return first_char in self.capitals or first_char in self.lowercase
    
    # private method
    def _check_capitals(self, password):
        count = sum(1 for char in password if char in self.capitals)
        return count <= 2
    
    # private method
    def _check_symbols(self, password):
        count = sum(1 for char in password if char in self.symbols)
        return count <= 2