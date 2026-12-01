#!/bin/env python3

class Student:
	# Class Variable
	college = "C-DAC Bangalore"

	def __init__(self, name, roll_no, marks):
		# Instance Variables
		self.name=name
		self.roll_no=roll_no
		self.marks=marks

	def display_info(self):
		print("Name: ", self.name)
		print("Roll No:", self.roll_no)
		print("Marks:", self.marks)
		print("College:", Student.college)

s1 = Student("Rahul", 101, 85)
s2 = Student("Priya", 102, 90)

s1.display_info()
print()
s2.display_info()



Student.college = "C-DAC Pune"
print("\n---- After Changing College")

s1.display_info()
print()
s2.display_info()
