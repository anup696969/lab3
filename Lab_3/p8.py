numbers = [10, 15, 20, 25, 30]

divisible_by_ten= filter(lambda x: x % 10 == 0, numbers)
print(list(divisible_by_ten))