import csv

class StudentDataError(Exception):
    pass

class InvalidMarksError(StudentDataError):
    pass

class MissingFieldError(StudentDataError):
    pass

class NotANumberError(StudentDataError):
    pass

def validate_row(row):
    if row['name'] == '':
        raise MissingFieldError("Name is not present : Invalid ENTRY")
    
    elif row['marks'] is not isinstance(row['marks'],int):
        raise NotANumberError("Marks is not an integer : Invalid ENTRY")
    
    else:
        try:
            grade = calculate_grade(row['marks'])
            row['grade'] = grade
        
        except NotANumberError as e:
            print(e)
    
    return row
    


    
def calculate_grade(marks):
    if marks >= 90 and marks <= 100:
        return "A"
    
    elif marks >= 80 and marks <= 90:
        return "B"
    
    elif marks >= 60 and marks <= 80:
        return "C"
    
    elif marks >= 40 and marks <= 60:
        return "D"
    
    elif marks >= 0 and marks <= 40:
        return "F"
    
    else:
        raise NotANumberError("Marks are invalid : Invalid Entry")
    



with open('students.csv','r') as file:
    data = csv.DictReader()
    for row in data:
        try:
            validate_row(row)
        
        except (InvalidMarksError , MissingFieldError , NotANumberError) as e:
            print("Error : ",e)
        
