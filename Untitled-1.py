# name= input('Enter Your name: ')
# color=input("Enter your favorite color: ")
# print(name +' Likes ' + color +" color")

## print different data type in one line also convert datatypes
# weight=input("Enter your weight in pounds: ")
# cov_weight=float(weight)*0.45
# name='hi'
# print(cov_weight ,name+" Is  your KG weight") 

## string display method
# course='Python brginner course:'
# course1="python's brginer course
# course2='''pyhthon 
# brgniner 
# course'''
# print(course)
# # first is index and second is length
# print(course[:])
# print(course[0:])
# print(course[:5])
# print(course[:-1])
# print(course[-1:])
# print(course[0:7])
# print(course[1:-1])

## string pre fromats
# first_n='Yasir'
# last_n='Khan'
# print(first_n ,'[',last_n,'] is a full name:' )
# ## format
# print(f'{first_n} [{last_n}] is a full name:')

##string method it only modify for atime when it call not change anything
# course='Python brginner Cours:'
# print(course.format())
# print(course.upper())
# print(course.lower())
# print(course)
# ## it will find a char in a course but only show you there index number
# print(course.find('b'))
# print(course.find('c'))
# print(course.find('Cours'))
# ## we also replace any char or word
# print(course.replace('b','B'))
# print(course.replace('Cours','Course'))

## in word work in python is find or search aword in sentence or antthing
course= "Python brginner Cours:"
print('Python' in course)
print('python' in course)
 
list=[1,2,3]
print(1 in course)
print(4 in course)