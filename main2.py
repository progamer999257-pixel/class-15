try:
    int1=int(input("Enter a number: "))
    int2=int(input("Enter another number: "))
    quoetent=int1/int2
    print(f"The quotent of {int1} divided by {int2} is {quoetent}.")
except ZeroDivisionError:
    print("You cannot divide a number by zero.")
except SyntaxError:
    print("Please check the way the code was written.")
except ValueError:
    print("Please enter a integer.")
except:
    print("Something went wrong...")
finally:
    print("Thank you!")