class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # prereq[i] = [a,b]. you have to take b if you want to take a
        # total numCourses courses that you have to take, in the range of 0-courses-1
        # '''
        # approach: build an adjacency list that we can use to track the courses 
        #     we need to take from each starting course. we also need to track 
        #     cycles in our traversal, which can be done with a set that tracks 
        #     courses we've already processed
        #     we also need a set that tracks the courses to process next in the dfs
        #     traversal
        #     we know that we can return true if the size of that visited set is 
        #     equivalent to the value of numCourses
        # '''
        adj_list = {course: [] for course in range(numCourses)}

        for course, prereq in prerequisites: # build adj list
            adj_list[course].append(prereq)

        visiting = set()
        completed = set()

        def dfs(course): # course is courseno
            # check if theres a cycle (aka the prereq is already in the visiting set)
            if course in visiting:
                return False

            # check if this course is already processed
            if course in completed: 
                return True

            # dfs logic here is that we add this course in a path, and then check every downstream
            # course in that path. that tells us if there is any cycle
            # if we dont find a cycle, remove this from the path and mark it as fully cleared
    
            visiting.add(course) # we are now visiting this course (tbd until we verify no cycles)

            for prereq in adj_list[course]:
                if not dfs(prereq): # try to drill deeper into this prereq, if the prereq doesnt work, 
                                    # the course we're looking at right now won't 
                    return False
            
            completed.add(course)
            visiting.remove(course)
            return True

        for course in range(numCourses): # this is because its not guaranteed that every course is linked
                                         # checking if the coures is completed saves computation
            if not dfs(course):
                return False
        
        return True

# time: O(V + E)
# where V is num courses, E is prereqs
# without completed set, the time complexity becomes exponential







            




        








        