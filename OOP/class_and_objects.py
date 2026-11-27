#!/bin/env python3

class Student:
	# Method
	def introduce(self):
		print("My name is", self.name)
		print("My age is", self.age)


# Creating objects
s1 = Student()
s2 = Student()

# Assigning values
s1.name = "Priya"
s1.age = 22

s2.name = "Tanishq"
s2.age = 23

# Calling the method
print("\n")
s1.introduce()
print("\n")
s2.introduce()
