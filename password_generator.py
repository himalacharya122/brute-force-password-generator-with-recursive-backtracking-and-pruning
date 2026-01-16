"""
Generate Password using Backtracking Algorithm
Generate all valid passwords of given length with pre-defined rules
"""


class PasswordGenerator:
    """
    Generates passwords using backtracking with rules
    
    Time Complexity: O(n^L) where n=15 chars, L=length (with pruning)
    """
    
    def __init__(self):
        """Initialize character sets and results storage"""
        # character sets
        self.capitals = ['A', 'B', 'C', 'D', 'E']
        self.lowercase = ['a', 'b', 'c', 'd', 'e']
        self.digits = ['1', '2', '3', '4', '5']
        self.symbols = ['$', '&', '%']
        
        # store valid passwords
        self.passwords = []
        
        # track algorithm stats
        self.total_attempts = 0
        self.pruned_branches = 0
    
    
    def generate_all_passwords(self, length):
        """
        Main method to generate all valid passwords
        
        Time: O(n^L) with pruning
        
        Args:
            length: desired password length
        
        Returns:
            List of all valid passwords
        """
        if length < 4:
            print("A valid password requires at least length 4 to meet all constraints.")
            return []
        
        # reset state for a new generation
        self.clear_results()

        # intial counts
        counts = {
            'capitals': 0,
            'lowercase': 0,
            'digits': 0,
            'symbols': 0
        }

        # recurse from 0 index
        self._backtrack(0, "", counts, length)

        return self.passwords
    
    
    # private method
    def _backtrack(self, position, current_password, counts, length):
        """
        Recursive backtracking algorithm with pruning
        
        Args:
            position: current position (0 to length-1)
            current_password: password built so far
            counts: character type counts {'capitals': 0,'lowercase': 0, 'digits': 0, 'symbols': 0}
        """
        self.total_attempts += 1

        # if password has reached the target length
        if position == length:
            if self._is_complete_and_valid(counts):
                self.passwords.append(current_password)
            return
        
        # pruning: check if still possible to meet remaining constraints
        if not self._is_valid_to_continue(position, length, counts):
            self.pruned_branches += 1
            return
    
        # get valid characters for this specific position based on rules
        valid_chars = self._get_valid_chars(position, counts)

        # try each valid characters
        for char in valid_chars:
            # update counts for the next recursive call
            new_counts = self._update_counts(counts, char)

            # recurse to the next position
            self._backtrack(
                position + 1,
                current_password + char,
                new_counts,
                length
            )

    
    # private method
    def _get_valid_chars(self, position, counts):
        """
        Get valid characters for current position based on rules and current counts

        Returns:
            List of valid characters for this current position
        """
        valid_chars = []

        # rule 2: first position must be a letter
        if position == 0:
            valid_chars += self.lowercase + self.capitals
        else:
            # rule 3: can add upto 2 capital letters
            if counts['capitals'] < 2: valid_chars += self.capitals
            
            # rule 4: can add upto 2 symbols
            if counts['symbols'] < 2: valid_chars += self.symbols

            # can add as many lowercase letters and digits
            valid_chars += self.lowercase + self.digits
        
        return valid_chars

    
    # private method
    def _is_complete_and_valid(self, counts):
        """
        Check if password meets all constraints 
        Must have at least one from each category
        
        Returns:
            True if valid, False if not valid
        """
        # rule 1: must include at least 1 element from each category
        has_capital = counts.get('capitals', 0) > 0
        has_lowercase = counts.get('lowercase', 0) > 0
        has_digit = counts.get('digits', 0) > 0
        has_symbol = counts.get('symbols', 0) > 0

        return has_capital and has_lowercase and has_digit and has_symbol
    
    # private method
    def _is_valid_to_continue(self, position, length, counts):
        """
        Pruning optimization: check if valid password can still be made from current state
        
        If more categories are needed than remaining positions, prune this branch
        
        Returns:
            True if still possible to complete, False to prune
        """
        # calculate remaining positions
        remaining_positions = length - position

        # count how many categories need at least 1
        required_categories = 0

        if counts['capitals'] == 0: required_categories += 1
        if counts['lowercase'] == 0: required_categories += 1
        if counts['digits'] == 0: required_categories += 1
        if counts['symbols'] == 0: required_categories += 1

        return remaining_positions >= required_categories

    
    # private method
    def _update_counts(self, counts, char):
        """
        Update counts dictionary based on character type

        Returns:
            New counts dictionary
        """
        # copy original counts to new counts
        new_counts = counts.copy()

        if char in self.capitals:
            new_counts['capitals'] += 1
        elif char in self.lowercase:
            new_counts['lowercase'] += 1
        elif char in self.digits:
            new_counts['digits'] += 1
        elif char in self.symbols:
            new_counts['symbols'] += 1

        return new_counts

    
    # private method
    def _get_char_type(self, char):
        """
        Check which category a character belongs to
        
        Returns:
            'capitals', 'lowercase', 'digits', or 'symbols'
        """
        if char in self.capitals: return 'capitals'
        if char in self.lowercase: return 'lowercase'
        if char in self.digits: return 'digits'
        if char in self.symbols: return 'symbols'

        return None
    
    
    def save_to_file(self, filename="passwords.txt"):
        """
        Save all generated passwords to a file with indices
        Format: "1 Aa1$"
        
        Args:
            filename: output file path
        """
        try:
            with open(filename, 'w') as f:
                for idx, pwd in enumerate(self.passwords, 1):
                    f.write(f"{idx} {pwd}\n")
            print(f"Successfully saved {len(self.passwords)} passwords to {filename}")
        except IOError as e:
            print(f"Error saving to file: {e}")
    
    
    def get_stats(self):
        """
        Get generation statistics
        
        Returns:
            Dictionary with stats (total passwords, attempts, pruned...)
        """
        return {
            'total_passwords': len(self.passwords),
            'total_attempts': self.total_attempts,
            'pruned_branches': self.pruned_branches,
            'efficiency_score': f"{(self.pruned_branches / self.total_attempts * 100):.2f}%" if self.total_attempts > 0 else "0%"
        }
    
    
    def print_summary(self):
        """
        Print summary of password generation
        """
        stats = self.get_stats()

        print(f"Password Generation Summary\n")
        print(f"Passwords Found:  {stats['total_passwords']}")
        print(f"Total Attempts:   {stats['total_attempts']}")
        print(f"Branches Pruned:  {stats['pruned_branches']}")
        print(f"Pruning Success:  {stats['efficiency_score']}\n")
    
    
    def clear_results(self):
        """
        Clear stored passwords and reset the counters
        """
        self.passwords = []
        self.total_attempts = 0
        self.pruned_branches = 0