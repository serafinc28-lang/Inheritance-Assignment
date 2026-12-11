class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age
  def greet(self):
    print("Hello, my name is " + self.name)

class Employee(Person):
  def __init__(self, name, age, job):
    super().__init__(name, age)
    self.job = job
  def greet(self):
    print("Hi I'm " + self.name + " and I'm a " + self.job)

class Engineer(Person):
  def __init__(self, name, age, job):
    super().__init__(name, age)
    self.job = job
  def greet(self):
    print("Hi I'm " + self.name + " and i'm a " + self.job)
    def build(self):
      print(self.name + " is building a rocket engine mark 44")

class Engineer(Person):
  def __init__(self, name, age, job):
    super().__init__(name, age)
    self.job = job
  def greet(self):
    print("Hi I'm " + self.name + " and i'm a " + self.job)
  def build(self):
    print(self.name + " is building a bridge")


p1 = Person("Emil", 36)
p2 = Person("Jackson", 99)
p3 = Employee("Doug Dimmadome", 45, "Owner of the Dimmsdale Dimmadome")
p4 = Employee("Sara", 25, "Accountant")
p5 = Employee("James", 30, "Team Rocket Agent")
p6 = Engineer("dave", 41, "Team lead in aerospace engineering")
p7 = Engineer("Bryan", 22, "Mechanical and building engineer")

print(p1.name)
print(p1.age)
p1.greet()
p2.greet()
p3.greet()
p4.greet()
p5.greet()
p6.greet()
p6.build()
p7.greet()
p7.build()