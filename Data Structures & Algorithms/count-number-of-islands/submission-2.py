class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        '''
        this is a typical graph bfs problem where we explore neighbors 
        in the 4 cardinal directions. the only difference is that we track
        some set or subset for each bfs traversal chain. as soon as all the 1 
        neighbors for an original 1 are explored, we end the inner recursion and 
        stop tracking the set. count the number of sets?

        no, all we need to do is track the number of unique entries into the bfs traversal, since that 
        goes through all the connected "1" neighbors
        '''

        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        ROW, COL = len(grid), len(grid[0])
        visited = set()

        count = 0

        def bfs(row, col): # start an exploration at a given node
            # take the next elem in the queue and then add all its neighbors
            
            # create the path, add this node as the first iteration 
            path = deque()
            path.append((row, col))
            visited.add((row, col))

            while path: # this goes until all neighbors that are valid are visited
                x, y = path.popleft()

                for dx, dy in directions: # do the transformation
                    newx = x + dx
                    newy = y + dy
                    if ((newx, newy) not in visited and 0 <= newx < ROW and 0 <= newy < COL and grid[newx][newy] == "1"): # found a valid neighbor, add it to path so we can find its neighbors and mark it visited
                        path.append((newx, newy))
                        visited.add((newx, newy))

        for row in range(ROW):
            for col in range(COL):
                if grid[row][col] == "1" and (row,col) not in visited:
                    bfs(row, col)
                    count += 1


        return count

                