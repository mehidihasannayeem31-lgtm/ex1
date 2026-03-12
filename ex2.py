grade=input("Enter your grade:")
gd=float(grade)

#The score between 0.0 to 1.0 following these grade;
if gd>=0.9 and gd< 1.0:
    print("A")
elif gd< 0.9 and gd>=0.8:
    print("B")
elif gd < 0.8 and gd >=0.7:
    print("C")
elif gd< 0.7 and gd>= 0.6:
    print("D")
elif gd < 0.6 and gd >= 0.0:
    print("F")
else:
    print("Error")
