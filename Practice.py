#Comments
#
#Variables
bong = 0 
boolean_one= True
#Datatypes 
#Loops
while boolean_one==True:
  if bong == 2:
    boolean_one=False
  else:
    bong +=1
    print(bong)
for i in range(5):
  print(i)
#Conditional
#Functions
def greeting(name):
  print(f"Hello {name}, nice to meet you!")

name = "Angel"
greeting(name)
#DS&A
student_names = ["Bob", "Julian", "Steve", "Arnold", "Denzel"]


#Graduation Activity 

class Student:
    def __init__(self, name, major, tuition, credits, entry_year):
        self.name = name
        self.major = major
        self.tuition = tuition
        self.credits = credits
        self.entry_year = entry_year

# 1. Initialize your list of students
students = [
    Student("Alice", "Computer Science", 500, 124, 2022),
    Student("Bob", "Biology", 1500, 130, 2021),
    Student("Charlie", "Finance", 0, 110, 2022),
    Student("Dana", "Political Science", 200, 120, 2022)
]

current_year = 2026 # Assuming current year for the calculation

# 2. Loop through the structure to check eligibility
graduating = []
not_graduating = []

for s in students:
    # Logic: Balance < 1000 AND credits >= 120 AND major exists AND year >= entry + 3
    is_eligible = (
        s.tuition < 1000 and 
        s.credits >= 120 and 
        s.major is not None and 
        current_year >= (s.entry_year + 3)
    )
    
    if is_eligible:
        graduating.append(s.name)
    else:
        not_graduating.append(s.name)

print(f"Congratulations Graduates: {', '.join(graduating)}")
print(f"Needs more time: {', '.join(not_graduating)}")
