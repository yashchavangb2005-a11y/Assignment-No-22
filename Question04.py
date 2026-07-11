from multiprocessing import Pool
import time

def Power_sum(No):
    total=0
    for i in range(1,No+1):
        total =total + i**5
    return total


def main():
    numbers=[1000000,2000000,3000000,4000000]

    start=time.perf_counter()

    P=Pool()
    result=P.map(Power_sum,numbers)

    print(result)


    P.close()
    P.join()

    end =time.perf_counter()

    print("Execution Time :",end - start)

















if __name__ == "__main__":
    main()