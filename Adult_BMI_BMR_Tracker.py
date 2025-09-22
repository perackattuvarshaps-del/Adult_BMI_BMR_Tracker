
class AdultBMIBMRTracker:
    def __init__(self,name:str,age:int,gender:str,height:float,weight:float):
        
        self.name = name
        self.gender=gender
        self.age=age
        self.height=height
        self.weight=weight

        register={}
        register["name"]=name
        register["age"]=age
        register["gender"]=gender.capitalize()
        register["height_cm"]=height
        register["weight_kg"]=weight

        print(f"Your details entered successfully \n {register}")


    def bmi_calculation(self):
        self.height_m =self.height/100
        bmi=(self.weight/(self.height_m)**2)
        self.bmi = round(bmi,2)

        print(f"Your BMI : {self.bmi} kg/m^2")          

    def bmi_category_advice(self):
        if self.bmi<18.5:

            category_advice=["BMI category: underweight",
                            "Weight is less than the normal recommended weight.",
                            "Eat more nutritious food with adequate exercise."]
           

        elif self.bmi>18.5 and self.bmi<=24.9:

            category_advice=["BMI category : normal",
                             "Weight is within the normal recommended weight.",
                              "Maintain your weight with adequate exercise."]
            

        elif self.bmi>=25 and self.bmi<=29.9:

            category_advice=["BMI category : overweight",
                             "Weight is more than the normal recommended weight.",
                             "Follow a balanced diet and bring down your weight with more exercise."]
            
        elif self.bmi>=30 and self.bmi<=34.9:

            category_advice=["BMI category : obese class I",
                             "An early stage of obesity,consult a doctor first.",
                             "Follow a balanced diet, stay active daily,get enough sleep.",
                             " Aim for gradual weight loss."]
           

        elif self.bmi>=35 and self.bmi<=39.9:

            category_advice=["BMI category : Obese class II",
                            "Moderate obesity,Consult a doctor, follow a balanced diet.",
                             "Exercise regularly,improve sleep,manage stress.",
                             "Aim gradual and steady weight loss under medical supervision."]
            
        else:
            category_advice=["BMI category :Obese class III",
                             "Follow a strict balanced diet.",
                             "Engage in safe physical activity,improve sleep,manage stress.",
                             "Aim for steady and medically supervised weight loss."]

            
        for i in category_advice:
            print(i)

    def bmr_calculation(self):

        # Mifflin-St.Jeor equation

        if self.gender == "male":
            bmr = (10*self.weight)+(6.25*self.height)-(5*self.age)+5

        elif self.gender=="female":
             bmr = (10*self.weight)+(6.25*self.height)-(5*self.age)-161                                            
                
        self.bmr=round(bmr,2)

        print(f"Your BMR : {self.bmr} kcal/day")


print("===== Welcome to the AdultBMIBMRTracker ====")

print("Please enter your details")

try:
    
    Attempts = 3
    while Attempts>0:
        name=input("Enter your name(alphabets only) : ").lower().capitalize()
        if name.replace(" ","").isalpha():
            break
        else:
            Attempts-=1
            print(f"Invalid name input, {Attempts} attempts left")
            
            if Attempts==0:
                print("Too many invalid name inputs, exiting from the Tracker\n Please revisit the Tracker")
                
                exit()        

    gender = input("Enter the gender Male or Female : ").lower()

    if gender=="male" or gender=="female":
       pass
    else:
        raise ValueError

    age= int(input("Enter your age(years) : "))

    if age<=0:
        raise ValueError
    elif age<=19:
        print("This Tracker is not valid for children(0-9 years) and Adolescents(10-19 years)")

    else: 
        height=float(input("Enter your height in centimeters : "))

        if height<=0:
            raise ValueError
        
        weight= float(input("Enter your weight in kilograms : "))
        
        if weight<=0:
            raise ValueError
        
        user = AdultBMIBMRTracker(name,age,gender,height,weight)

        print("BMI (Body Mass Index) is a measure of weight relative to height.")

        print("BMR (Basal Metabolic Rate) is the calories your body needs at rest to keep you alive.")

        choice = input("Check your BMI or BMR or both: ").lower()
        
        if choice=="bmi":
            user.bmi_calculation()
            user.bmi_category_advice()

        elif choice=="bmr":
            user.bmr_calculation()

        elif choice =="both":
            user.bmi_calculation()
            user.bmi_category_advice()   
            user.bmr_calculation()

        else:
           print("invalid input")
        
        
except ValueError:
    print("Invalid inputs: gender must be male or female,and height,age,and weight must be positive numerical values")                
                   