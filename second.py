n = i = int(input("Enter how many numbers do you wish to compare: "))
num1 = -999
num2 = -999
while i > 0 :
	num = int(input("Enter number :"))
	print("#",n-i+1,".",num)
	if num > num2 :
		if num > num1 :
			num2 = num1
			num1 = num
		else :
			num2 = num;
	i-=1

print("1. ",num1)
print("2. ",num2)
