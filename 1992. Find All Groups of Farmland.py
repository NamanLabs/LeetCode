class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []

        for r1 in range(m):
            for c1 in range(n):
                if land[r1][c1] == 1:
                    r2, c2 = r1, c1

                    # Find the bottom-most row of this rectangle
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    # Find the right-most column of this rectangle
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    # Mark the entire rectangle as visited (0)
                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            land[i][j] = 0

                    res.append([r1, c1, r2, c2])

        return res
