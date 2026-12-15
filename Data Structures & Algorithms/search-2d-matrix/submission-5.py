class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        def idxToPos(i):
            # 11 -> (2, 3)
            
            r = i // COLS
            c = i % COLS

            """
            11 % ROWS = 2 -> row 2
            11

            11 % COLS = 3
            11 // COLS = 2

            1 % COLS = 1
            1 // COLS = 0
            """
            return (r, c)




        ROWS = len(matrix)
        COLS = len(matrix[0])

        length = ROWS * COLS # 12

        left = 0
        right = length - 1 # 11

        mid_idx = (left + right) // 2

        r, c = idxToPos(mid_idx)

        # 0, 3 -> 
        if matrix[r][c] == target:
            return True

        while matrix[r][c] != target and left <= right:

            mid_idx = (left + right) // 2

            r, c = idxToPos(mid_idx)

            mid_val = matrix[r][c]

            # Prevents inf loop, base case of not found
            if left == right and mid_val != target:
                return False

            if mid_val == target:
                return True
            elif mid_val > target:
                # this value is higher than we're looking for
                # so move right pointer down
                right = mid_idx - 1
            elif mid_val < target:
                # we've checked that mid isn't target, so move + 1 
                # to ensure we're narrowing bounds
                # done with left, because of the rounding down done for mid
                left = mid_idx + 1 

            
        return False

            










