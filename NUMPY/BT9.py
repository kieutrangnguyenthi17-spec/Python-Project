import numpy as np
def broadcast(vec,n):
    result=[]
    for x in vec:
        result.append([x]*n)
    return  np.array(result)
def main():
    vec=np.array([6,7])
    n=4
    print(broadcast(vec,n))
main()