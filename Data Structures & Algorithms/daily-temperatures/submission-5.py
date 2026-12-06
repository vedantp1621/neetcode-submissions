# for this problem, the stack has to be decreasing (small elem first)
# that way, when we process something larger, the smallest can take into effect first
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = [] 

        for i, temp in enumerate(temperatures): # gets each index and temperature
            while stack and temp > stack[-1][0]: # while we are greater than the top of the stack
                stackTemp, stackI = stack.pop()
                result[stackI] = i - stackI
            
            stack.append((temp, i)) # we are not greater than the top of the stack, our temp is decreasign 

        return result