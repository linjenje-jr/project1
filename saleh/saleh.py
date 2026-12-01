def student_info():
    student_details = {}
    course = {}
    modules = {}
    student_details['Registration Number'] = input('enter registration number')
    student_details['First Name'] = input('enter first name')
    student_details['Middel Name'] = input('enter middel name')
    student_details['last name'] = input('enter last name')
    course[input('enter course code')] = input('enter c0urse name')
    No_modules = int(input('how many module do you study'))
    modules[input('enter module code')] = input('enter module name')
    for No_module in range(No_modules-1):
        modules[input('enter another module code')] = input('enter another module name')
    for name,value in student_details.items():
        print(f'{name}: {value}')
    print('COURSE')
    for name,value in course.items():
        print(f'{name}: {value}')
    for name,value in modules.items():
        print(f'{name}: {value}')

student_info()