try:
    number=int(input("Enter a number: "))
    if number%2==0:
        print("The number is even")
    else:
        print("The number is odd.")
    for i in range(0,number+1):
        if i%2==0:
            print(i)
except ValueError:
    print("Enter a integer.")
except SyntaxError:
    print("check how the code was written...")
except:
    print("Oops, something went wrong...")
finally:
    print("Thank you!")