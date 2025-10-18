try :
     num_1=int(input("Enter any number:"))
     num_2=int(input("Enter any number:"))
     result=num_1/num_2
     print("Result is", result)
     print("Result is", result1)

except ZeroDivisionError:
       print("Division by zero is not allowed")
except ValueError:
       print("Please enter a numerical value")

except:
  print("Some error has occured")
finally:
  print("I will be executed no matter what.")
