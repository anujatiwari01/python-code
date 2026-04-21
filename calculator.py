# def calculator():
#  firstvalue=int(input("enter a first number:"))
#  secondvalue=int(input("enter a second number:"))
#  operation=input("enter an operation(sum,subtract,multiply,divide):" )
 
#  if operation==("sum"):
#    print(firstvalue+secondvalue)
#  elif operation==("multiply"):
#     print(firstvalue*secondvalue)
#  elif operation==("divide"):
#     print(firstvalue/secondvalue)
# calculator()


def sum(a,b):
	return a+b 

def subtract(a,b):
	print (a-b) 

def multiply(a,b):
	print(a*b)

def menu():
	a= int(input("Enter first Number :: "))
	b= int(input("Enter second  Number :: ")) 

	operation = input ("Enter a operation to perform +, -, *, /")

	if operation == '+':
		result = sum(a,b)
		print(f"the sum is {result}")
	elif operation == '-':
		subtract(a,b)
	elif operation=='*':
		multiply(a,b)

	else: 
		print('Invalid Choice')

menu()