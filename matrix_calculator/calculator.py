import numpy as np

def input_matrix(name):
    m=[]
    print(f"Enter numbers of 2x2 matrix for {name}")
    for i in range(2):
        temp = []
        for j in range(2):
            x=int(input())
            temp.append(x)
        m.append(temp)
    return np.array(m)

def add_matrices(A,B):
    return np.add(A,B)
def matrix_multiplication(A,B):
    return np.dot(A,B)
def transpose_matrix(A):
    return np.transpose(A)
def subtract_matrix(A,B):
    return np.subtract(A,B)

while True:
    print("Choose a matrix operation")
    print("1. Addition")
    print("2. Matrix Multiplication")
    print("3. Transpose")
    print("4. Subtraction")
    print("9. Exit")

    choice = int(input("Enter Choice  "))
 
    if choice==1:
        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")
        print("Result of Addition is:\n",add_matrices(A,B))
        break
    if choice==2:
        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")
        print("Result of Matrix Multiplication is:\n",matrix_multiplication(A,B))
        break
    if choice==3:
        A = input_matrix("Matrix A")
        print("Result of Transpose is:\n",transpose_matrix(A))
        break
    if choice==4:
        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")
        print("Result of Subtraction is:\n",subtract_matrix(A,B))
        break

    
    elif choice==9:
        break
 


    