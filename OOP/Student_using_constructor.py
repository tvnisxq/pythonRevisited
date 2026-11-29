#!/bin/env python3

class Student:
	def __init__(self, name="Unknown", roll_no=0, marks=0):
		self.name = name
		self.roll_no = roll_no
		self.marks = marks

	def display_details(self):
		print("Name: ", self.name)
		print("Roll no: ", self.roll_no)
		print("Marks: ", self.marks)

s1 = Student("Rahul", 101, 85)
s2 = Student()

s1.display_details()
s2.display_details()
