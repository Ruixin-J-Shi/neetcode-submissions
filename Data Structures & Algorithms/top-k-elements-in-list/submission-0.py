class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)

        for n in nums:
            freq[n] += 1

        res = sorted(freq.items(), key=lambda x:x[1], reverse=True)

        # (5,5),(2,4)... (num,count)

        newRes = []

        for n, count in res[:k]:
            newRes.append(n)

        return newRes

        #res = [n for n, count in res[:k]]

        



        