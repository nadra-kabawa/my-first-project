A = int(input("enter the first number:"))
B = int(input("enter the second number:"))
OPP = input("Choose operation (+, -, *, /):")
if OPP=="+":
	print(A + B)
if OPP=="-":
	print(A - B)
if OPP=="*":
	print(A * B)
if OPP=="/":
	if B==0:
		print("error")
	else:
	    print(A / B)


