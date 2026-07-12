def student(bengali, computer, english):
    return bengali + computer + english

def percent(total):
    return(total/300)*100
    
def grade(percent):
    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 50:
        return "D"
    else:
        return "You're Fail Try Next Year"
    
def result(percent):
    if percent >= 50:
        return "PASS"
    else:
        return "FAIL"
        
name = input("Enter your name :")

bengali = int(input("Enter your marks :"))
computer = int(input("Enter your marks :"))
english = int(input("Enter your marks :"))

total = student(bengali, computer, english)
percentage = percent(total)
student_grade = grade(percentage)
stdunet_result = result(percentage)

print("Name :", name)
print("Total :", total)
print("percentage :", percentage)
print("Grade :", student_grade)
print("Result :",stdunet_result )