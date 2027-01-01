class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        largest = max(piles)
        if h == len(piles):
            return largest

        curr_k = largest // 2
        lowest_k = largest
        upper_bound = largest
        lower_bound = 1
        while lower_bound <= upper_bound:
            curr_k = (lowest_k + lower_bound) // 2
            print(curr_k, lower_bound, upper_bound)
            current_time = 0
            for i in range(len(piles)):
                current_time += -(-piles[i] // curr_k)
            if current_time <= h:
                lowest_k = curr_k
                upper_bound = curr_k - 1
            else:
                lower_bound = curr_k + 1
            



        return lowest_k
