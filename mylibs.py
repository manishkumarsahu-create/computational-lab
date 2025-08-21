

def rand(xo=0.1,c=0.5,n=1000):
    x = xo
    nums = []
    for _ in range(n):
        x = c * x * (1 - x)
        nums.append(x)
    return nums

def lcg(seed=0.1, a=1103515245, c=12345, m=32768, n=10000):
    num = []
    x = seed
    for _ in range(n):
        x = (a * x + c) % m
        num.append(x)
    return num

def gauss_jordan(matrix):
    mat = [row[:] for row in matrix]
    rows = len(mat)
    cols = len(mat[0])

    for i in range(rows):
        #  Find pivot row 
        max_row = i
        max_val = abs(mat[i][i])
        for r in range(i+1, rows):
            if abs(mat[r][i]) > max_val:
                max_val = abs(mat[r][i])
                max_row = r
        
        # Check if pivot is zero
        if mat[max_row][i] == 0:
            raise ValueError("Singular matrix or no unique solution.")

        # Swap rows
        if max_row != i:
            mat[i], mat[max_row] = mat[max_row], mat[i]

        # Normalize pivot row 
        pivot = mat[i][i]
        mat[i] = [val / pivot for val in mat[i]]

        # Eliminate other rows
        for r in range(rows):
            if r != i:
                factor = mat[r][i]
                mat[r] = [val_r - factor * val_i for val_r, val_i in zip(mat[r], mat[i])]

    return mat

