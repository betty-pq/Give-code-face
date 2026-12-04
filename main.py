Python 3.14.9 (tags/v3.14.9:ead82c0, Oct 21 2026, 06:26:14) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> Score1=float(input("Intro to Computing score: "))
... Score2=float(input("Calculus score: "))
... Score3=float(input("Written and Oral Communication score: "))
... #Collects scores from the student
... 
... if Score1<0 or Score2<0 or Score3<0 or Score1>100 or Score2>100 or Score3>100:
... 	print("Invalid score entered. Please crosscheck your scores.")
... 	exit()
... #Checks for invalid scores and stops the code if any score is invalid.
... 
... 
... if Score1>=90: 
... 	print("Intro to Computing grade: A*(Pass)")
... elif Score1>=80: 
... 	print("Intro to Computing grade: A(Pass)")
... elif Score1>=70:
... 	print("Intro to Computing grade: B(Pass)")
... elif Score1>=60:
... 	print("Intro to Computing grade: C(Pass)")
... elif Score1>=50:
... 	print("Intro to Computing grade: D(Fail)")
... elif Score1>=40:
... 	print("Intro to Computing grade: E(Fail)")
... else: 
... 	print("Intro to Computing grade: F(Fail)")
... 
... if Score2>=90:
... 	print("Calculus grade: A*(Pass)")
... elif Score2>=80:
... 	print("Calculus grade: A(Pass)")
... elif Score2>=70:
... 	print("Calculus grade: B(Pass)")
... elif Score2>=60:
... 	print("Calculus grade: C(Pass)")
... elif Score2>=50:
... 	print("Calculus grade: D(Fail)")
... elif Score2>=40:
... 	print("Calculus grade: E(Fail)")
... else:
... 	print("Calculus grade: F(Fail)")
... 
... 
... if Score3>=90:
... 	print("Written and Oral Communication grade: A*(Pass)")
... elif Score3>=80:
... 	print("Written and Oral Communication grade: A(Pass)")
... elif Score3>=70:
... 	print("Written and Oral Communication grade: B(Pass)")
... elif Score3>=60:
...     print("Written and Oral Communication grade: C(Pass)")
... elif Score3>=50:
    print("Written and Oral Communication grade: D(Fail)")
elif Score3>=40:
    print("Written and Oral Communication grade: E(Fail)")
else:
	print("Written and Oral Communication grade: F(Fail)")
#Determines the letter grade for each course


Average=(Score1+Score2+Score3)/3
print("Your average this semester is", Average)
#Calculating the average score

if Average>=60:
	print("Congratulations! You met the required passing average this semester and can progress to the next semester!")
else:
	print("Unfortunately, your average did not meet up to the requirement. You will have to retake one or more courses over the summer to progress.")
#Determining the overall verdict
