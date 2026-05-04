def calculate_bmi(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))

    # Calculate BMI
    bmi = weight / (height * height)
    
    # Display the calculated BMI
    print("BMI = " + str(bmi))

def calculate_bmi(height, weight):
    # 1. You MUST define the variable first!
    bmi = weight / (height * height)
    
    # 2. Now 'bmi' exists, so you can check the ranges
    if bmi < 18.5:
        print("Classification: Under Weight")
        return -1
    elif 18.5 <= bmi <= 25.0:
        print("Classification: Normal Weight")
        return 0
    else:
        print("Classification: Over Weight")
        return 1
        
# This calls the function
calculate_bmi(weight=57, height=1.00)
