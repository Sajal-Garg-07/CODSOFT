#Simple calculator.
def calculator():
  print("Welcome to the Arithemtic Calculator!")

  while True:
    try:
      num1 = float(input("\nEnter the first number: "))
      num2 = float(input("Enter the second number: "))
    except ValueError:
      print("Invalid input. Please enter numeric values.")
      continue

    print("\nChoose the operation to perform.")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    operation=int(input("Enter your choice 1/2/3/4/5 :-"))

    if operation==1:
      result=num1+num2
      symbol='+'
    elif operation==2:
      result=num1-num2
      symbol='-'
    elif operation==3:
      result=num1*num2
      symbol='*'
    elif operation==4:
      if num2==0:
        print("Error:cannot divide a number by 0.")
        continue
      else:
        result=num1/num2
        symbol="/"
    elif operation==5:
      print("Exiting calculator,Goodbye.")
      break
    else:
      print("Invalid choice !")
      continue
    print(f"Result: {num1} {symbol} {num2} = {result}")

calculator()
