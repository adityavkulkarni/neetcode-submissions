class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        seen = set()
        R = len(image)
        C = len(image[0])

        def dfs(r, c, col):
            if r < 0 or c < 0 or r >= R or c >= C:
                return
            if image[r][c] != col or image[r][c] == color:
                return
            # seen.add((r, c))
            image[r][c] = color

            dfs(r+1, c, col)
            dfs(r-1, c, col)
            dfs(r, c+1, col)
            dfs(r, c-1, col)

        dfs(sr, sc, image[sr][sc])
        return image
        