import numpy as np
students=np.array(["alisha","diksha","janhvi","riya"])
print(students)


marks=np.array([[77,87,99,89],[57,87,55,87],[88,68,56,99],[35,68,56,89]])
#subject wise marks
sub_avg=marks.mean(axis=0)
print(sub_avg)


#Student wise avg
stud_avg=marks.mean(axis=1)
print(stud_avg)

#students req academic support
at_risk=students[stud_avg<65]
print(at_risk)

#failed
failed=(marks<40).sum(axis=1)
print(failed)

#highest marks
highest=marks.max(axis=0)
print(highest)
hig=marks.max(axis=1)
print(hig)

#abv 75 on an avg
top_stud=students[stud_avg>75]
print("students abv 75 are:",top_stud)

#lowest in each sub
low=marks.min(axis=0)
print(low)

#count students who failed in each sub
failed_count=(marks<40).sum(axis=0)
print(failed_count)