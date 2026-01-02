# Take input for the student that he/she can attend the exam or not
medical_cause=input("did you have a medical cause Y or N: ")
#Take input of the attendance
atten = int(input("Enter the attendance of the student: "))

#Checking the user input predicting output accordingly
if medical_cause == 'Y' : #checking the conditions 1
    print ("You are allowed")
else:
    if atten>=75: #checking the condition 2
        print ('Allowed')
    else:
         print ("Not allowed")