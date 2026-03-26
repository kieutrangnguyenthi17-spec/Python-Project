import numpy as np

def transpose(mat):
    return mat.T
def main():
    mat = np.array([[1, 2],
                    [3, 4],
                    [5, 6]])
    print(transpose(mat))
main()