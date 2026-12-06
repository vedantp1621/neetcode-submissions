class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # dfs traversal after we find the first letter of the word
        # we track the index of the original word everytime we recurse to
        # a neighoboring node. This way we can ensure that we're processing
        # the letters in the right order

        # the constraint is that we have to move to a neighbor that is
        # not visited, so we have to track visited with a set as we go

        ROWS, COLS = len(board), len(board[0])
        visited = set()

        def dfs(row, col, index):
            if index == len(word): 
                return True

            if row < 0 or row >= ROWS or col < 0 or col >= COLS or (row, col) in visited or board[row][col] != word[index]:
                return False # filters out neighbor candidates that are invalid

            # backtrack into every possible neighbor (at each step it will check if valid)
            visited.add((row, col))

            result = (
                dfs(row + 1, col, index + 1) or
                dfs(row - 1, col, index + 1) or
                dfs(row, col + 1, index + 1) or 
                dfs(row, col - 1, index + 1)
            )
            visited.remove((row, col))

            return result

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True


        return False
            


        