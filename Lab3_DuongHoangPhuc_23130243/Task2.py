class employee:
    def __init__(self,id,name,birthYear,salaryRate):
        self.__id = id
        self.__name=name
        self.__birthYear = birthYear
        self.__salaryRate = salaryRate
    def getBirthYear(self):
        return self.__birthYear
    def __str__(self):
        return f'{self.__name}\t{self.__birthYear}'
class department:
    def __init__(self,name,employees):
        self.__name = name
        self.__employees = employees

    def countEmployee(self,year):
        return len([emp for emp in self.__employees if emp.getBirthYear() == year]) # duyệt list ([]) đếm xem trong list có nhân viên nào trùng năm sinh

    def findOldestEmployee(self):
        return min(self.__employees,key=lambda emp:emp.getBirthYear()) # trong danh sách các nhân viên tìm ra người có năm sinh nhỏ nhất là người lớn tuổi nhất

    def statByBirthYear(self):
        return {year:len([emp for emp in self.__employees if emp.getBirthYear()==year]) for year in {emp.getBirthYear() for emp in self.__employees}}

    def __str__(self):
        emp_str = "\n ".join([str(emp) for emp in self.__employees])
        return f"department: {self.__name,emp_str}"
       # return f'department({self.__name,self.__employees})'
e1 = employee(123,'Phuc',2005,1000000)
e2 = employee(123,'Phuc',2004,10000000)
e3 = employee(123,'Phuc',2003,100000000)

d = [e1,e2,e3]

d1 = department('12',d)

print('Count employees: ',d1.countEmployee(2004))
print('Find oldest employee: ',d1.findOldestEmployee())
print('Stat by birth year: ',d1.statByBirthYear())
