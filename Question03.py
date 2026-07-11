from multiprocessing import Pool

def prime_count(No):
    Count =0

    for i in range(2,No+1):
        prime=True

        for j in range(2,i):
            if i%j==0:
                prime=False
                break
        
        if prime:
            Count+=1

    return Count

def main():
    numbers = [10000,20000,30000,40000]

    P=Pool()

    result =P.map(prime_count,numbers)

    print(result)

    P.close()
    P.join()




if __name__ == "__main__":
    main()