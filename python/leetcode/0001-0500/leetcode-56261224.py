class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        arr = []
        tmp = [intervals[0][0],intervals[0][1]]
        for interval in intervals[1:]:
            if interval[0] <= tmp[1]:
                tmp[1] = max(interval[1], tmp[1])
            else:
                arr.append(tmp)
                tmp = [interval[0],interval[1]]
        arr.append(tmp)
        return arr

if __name__ == '__main__':
    sol = Solution()
    intervals = [[1,4],[2,3]]
    print(sol.merge(intervals))