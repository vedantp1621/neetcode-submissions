class Solution:
    def reorganizeString(self, s: str) -> str:
        # given string, we have to rearrange st no two adj chars are the same
        # we collect counts of each char in original str
        # loop through those counts and append those chars until all the 
        # counts are done
        # we return "" if any remaining char has > 1 count left

        # a:0 b: 0 c: 0 d: 0
        # a, b, c, d, b, c, d
        # abbaacd
        # a: 4 b: 2 c: 1 d: 1
        # a, b, a, b, c, a, d, a
        # a, b, c, d, a, b, a, a
        # greedy max heap

        # 1) get the counts of all the chars
        # 2) append those to a max heap
        # 3) run the steps, 
        # 3a) take the next max that is not held out
        # 3b) hold out this max
        # 

        frequencies = defaultdict(int) # {char: freq}
        for char in s:
            frequencies[char] += 1

        heap = []
        for char, freq in frequencies.items():
            heap.append((-freq, char))

        heapq.heapify(heap)

        result = []
        prev = None # if we are holding something out
        while heap: # while there is stuff to add
            freq, char = heapq.heappop(heap) # take the top 
                                             # we ensure that this heap only
                                             # has stuff that can be put in
            result.append(char)
            freq += 1 # because we store frequencies as negatives (max heap)

            if prev: # if there was something to hold out, we can now add it
                heapq.heappush(heap, prev)
            prev = (freq, char) if freq < 0 else None # so if there is still some of this char left, we have to hold it out
            

        return "" if prev else "".join(result)


        



       