class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        mapping = { 
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        res = []
        path = []

        def backtrack(i): # i is the index of the next digit we have to consider
            
            # Base case: selected one character for every digit
            if i == len(digits):
                res.append("".join(path))
                return

            # Explore every character for the current digit
            for char in mapping[digits[i]]:
                path.append(char)    # Make choice
                backtrack(i + 1)     # Recurse to next digit
                path.pop()           # Undo choice

        backtrack(0)
        return res

        