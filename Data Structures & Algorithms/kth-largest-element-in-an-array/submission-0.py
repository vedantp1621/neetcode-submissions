class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # we maintain a heap of limited size so that the top element is the one to return

        heap = []
        for num in nums:
            heapq.heappush(heap, num)

            if len(heap) > k: # dont let the heap grow bigger than k, so that the top elem
                              # is the smallest in the right k elements (in a sorted array)
                            
                heapq.heappop(heap)

        return heap[0]