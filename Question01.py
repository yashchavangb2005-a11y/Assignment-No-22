from multiprocessing import Pool 

def square_sum(N):
    total=0
    for i in range(1,N+1):
        total =total+i*i
    return total

def main():

    numbers =[3,5,7]

    P =Pool()


    result =P.map(square_sum,numbers)


    print(result)

    P.close()
    P.join()

if __name__ == "__main__":
    main()