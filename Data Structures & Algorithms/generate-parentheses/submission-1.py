class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # this is a combination problem, but we have to close the parenthesis
        # use stack to track the closing paretheiss

        # question at each step is so we pop from stack to close a parenthesis
        # or do we add a new open parenthesis

        # while n < 3
        # check base cases and edges
        # explore case where you add an open parenthesis:
        #   add open parenthesis to string and close to stack
        # remove that from stack and from the string
        # explore case where you close the last open, take from stack

        res = [] # finished combinations
        path = [] # current working path

        def backtrack(opened, closed): # we have to count the number of opened and closed to ensure edge cases

            if closed == opened == n:
                res.append("".join(path))
                return

            if opened < n: # ensure theres more to add
                path.append("(")
                backtrack(opened+1, closed)
                path.pop()

            if closed < opened: # ensure that the closed dont exceed opened
                path.append(")")
                backtrack(opened, closed+1)
                path.pop()


        backtrack(0,0)
        return res












