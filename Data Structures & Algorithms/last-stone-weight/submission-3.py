class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = -stones[i]
        heapq.heapify(stones)

        while stones:
            first = heapq.heappop(stones)
            if not stones:
                return -first
            second = heapq.heappop(stones)
            result = -first + second
            print(f"{result} = {-first} - {-second}")

            if result == 0:
                continue

            heapq.heappush(stones, -result)

        return 0