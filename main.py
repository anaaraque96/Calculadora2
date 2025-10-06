#1 función 
def addmultiplenumbers(numbers):
  return sum(numbers)
#2 función
def multiplymultiplenumbers(numbers):
  result = 1
  for number in numbers:
    result = result * number  
  return result 
  
  #3 función
def isiteven(num):
 if isinstance(num,int):
   return num % 2 == 0
 return False
#4 función
def isitaninteger(num):
 if isinstance(num,int):
   return True
 return False

def main():
  print("Hello learners!")
  print(addmultiplenumbers([2,3,-4,5]))
  print(multiplymultiplenumbers([2,3,-4,5]))
  print(isiteven(10))
  print(isitaninteger(7.3))

if __name__=="__main__":
  main()