import numpy as np

def replace_col(mat, col_ind):
    mat_copy = mat.copy()
    mat_copy[:, col_ind] = 1
    return mat_copy
def main():
    mat = np.array([[2, 3, 4],
                    [5, 6, 7],
                    [8, 9, 10]])
    print(replace_col(mat, 1))
main()
# A.T              # chuyển vị
# A @ B            # tích ma trận
# A * B            # tích Hadamard
# A[:, col] = 1    # thay cột