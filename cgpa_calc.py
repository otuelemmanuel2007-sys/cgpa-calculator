print("<<<<<<<<<<<<<  CGPA CALCULATOR  >>>>>>>>>>>>\n")
print("Input data diligently, unexpected data will cause program to restart.\n")

def get_data():

    grade_points = []
    credit_hours = []

    # PROMPT FOR TOTAL NUMBER OF COURSES.

    while True:
        try:
            total_courses = int(input("Enter the total number of courses you offer: "))
            if total_courses <= 0:
                print("Total number of courses can't be zero or lesser, try again.\n")
                continue
            break
        
        except ValueError:
            print("NOTE: the total number should be a positive integer, try again.\n")

    # PROMPTS FOR RECORDING GRADE POINTS AND CREDIT HOURS. 

    for courses in range(total_courses):
        while True:
            try:
                ask1 = float(input("Enter a course grade point: "))
                if ask1 <= 0:
                    print("Grade point can't be zero or lesser, try again.\n")
                    continue 
                grade_points.append(ask1)

            except ValueError:
                print("NOTE: The grade point should be a positive decimal number. \n")
                
            try:
                ask2 = int(input("Enter the respective credit hour(s): "))
                if ask2 <= 0:
                    print("Invalid credit hour(s), enter positive integers only: try again.\n")
                    continue
                credit_hours.append(ask2)

                break
                
            except ValueError:
                print("NOTE:  Credit hours can't be zero(0), try again. \n")
    return grade_points, credit_hours 
    

    # SUMMATION OF CREDIT HOURS AND RESPECTIVE MULTIPLICATION OF GRADE POINTS AND CREDIT HOURS

def cgpa_calculation(grade_points, credit_hours): 

    total_credit_hours = sum( hours for hours in credit_hours )   
    numerator = sum(grades * periods for grades, periods in zip(grade_points, credit_hours))
    cgpa_calc = round(numerator / total_credit_hours, 2)
    return total_credit_hours, cgpa_calc


print("\n")

    # RESULTS PRESENTATION.

def main():
    
    grade_points, credit_hours = get_data()    
    total_credit_hours, cgpa_calc = cgpa_calculation(grade_points, credit_hours)
    print("\n")
    print("<<<<<<<<<< RESULTS >>>>>>>>>>\n")
    print(f"Total credit hours: {total_credit_hours}")
    print(f"CGPA: {cgpa_calc}")

if __name__ == "__main__":
    main()