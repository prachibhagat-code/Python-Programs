start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

num = start
while num <= end:
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            print(num)
    num += 1
