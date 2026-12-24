from typing import List


class Solution:
    def countLocalMaximums(self, matrix: List[List[int]]) -> int:
        # 按单元格的值分组，对每个值构建“大于它”的二维前缀和。
        # 每个邻域只需一次矩形查询，再排除真实的四个角。
        n, m = len(matrix), len(matrix[0])
        groups = {}
        for r, row in enumerate(matrix):
            for c, x in enumerate(row):
                if x > 0:
                    groups.setdefault(x, []).append((r, c))

        ans = 0
        # 全部为 0 时不存在局部最大值。
        if not groups:
            return ans

        highest = max(groups)
        for x, cells in groups.items():
            if x == highest:
                ans += len(cells)
                continue

            prefix = [[0] * (m + 1) for _ in range(n + 1)]
            for r, row in enumerate(matrix):
                running = 0
                prev, cur = prefix[r], prefix[r + 1]
                for c, value in enumerate(row, 1):
                    running += value > x
                    cur[c] = prev[c] + running

            for r, c in cells:
                top, bottom = max(0, r - x), min(n, r + x + 1)
                left, right = max(0, c - x), min(m, c + x + 1)
                greater = (prefix[bottom][right] - prefix[top][right]
                           - prefix[bottom][left] + prefix[top][left])
                # 只排除行列距离均为 x 的角，不能排除裁剪后的角。
                for rr in (r - x, r + x):
                    for cc in (c - x, c + x):
                        if 0 <= rr < n and 0 <= cc < m and matrix[rr][cc] > x:
                            greater -= 1

                if greater == 0:
                    ans += 1

        return ans
