class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix[0])
        visited = set()
        for i in range(n):
            for j in range(n):
                if (i,j) not in visited:
                    temp = matrix[i][j]
                    matrix[i][j] = matrix[j][i]
                    matrix[j][i] = temp
                    visited.add((i,j))
                    visited.add((j, i))

        for i in range(n):
            matrix[i].reverse()
        #(i,j) -> (j,i)
