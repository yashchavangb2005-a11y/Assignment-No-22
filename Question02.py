from multiprocessing import Pool
import os

def factorial(No):
    fact=1
    for i in range(1,No+1):
        fact =fact*i

    print("Process Id :",os.getpid())
    print("Input Number :",No)
    print("factorial :",fact)
    return fact



def main ():

    numbers =[10,15,20,25]

    P =Pool()

    result =P.map(factorial,numbers)


    P.close()
    P.join()


if __name__ == "__main__":
    main()