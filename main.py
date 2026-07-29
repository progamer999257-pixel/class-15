try:
    num=int(input("Enter a number. "))
    print(num)
except ValueError as e:
    print("Please enter a interger.")
except:
    print("Something went wrong.")