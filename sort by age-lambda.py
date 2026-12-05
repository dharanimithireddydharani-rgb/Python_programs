students=[("Dharani",20,96),("Bhuvi",21,76),("Neelu",23,74),("Asha",19,67)]
by_age=sorted(students, key=lambda x:x[2])
print(by_age)


students=[("Dharani",20,),("Bhuvi",21,),("Neelu",23,),("Asha",19,)]
by_age=sorted(students, key=lambda x:x[1])
print(by_age)
