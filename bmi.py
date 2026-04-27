def calculate_bmi(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))

    # Calculate BMI
    bmi = weight / (height * height)
    
    # Display the calculated BMI
    print("BMI = " + str(bmi))

# Determine weight classification
    if bmi < 18.5:
        print("Classification: Under Weight")
    elif bmi <= 25.0:
        print("Classification: Normal Weight")
    else:
        print("Classification: Over Weight")
        
# This calls the function
calculate_bmi(weight=57, height=1.73)
