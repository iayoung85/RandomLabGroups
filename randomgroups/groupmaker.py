# -*- coding: utf-8 -*-
"""
Created on Tue Dec  6 08:32:48 2022

@author: Isaac Young

1. extract out data from a pandas data frame generating a list of all previous weeks, a list of all previous students
2. take attendance for the day while adding names for any new students.
3. for each student in attendance, determine if there are any people who have no possible legal partners
        isolate those people and let them make their own groups (using step 5) who will be going with a partner for a 2nd time
4. for each student in attendance determine if there are any people who have only one possible legal partner. 
        put that person with their only legal partner, and conduct round robin assignments for everyone else.
5. run permutations of the attendance order and for each permutation, do round robin grouping and pick a random grouping that follows all rules.
6. combine the groups created in steps 3, 4, and 5 together to generate the full group assignments for the week. 
7. output a running data file in xlsx and another data file that contains this weeks attendance as well as the weeks's group assignments. 

for students that have bi week assignment:
    generate a running tally of the number of times each student has been put in a group of 3. randomly assign the bi week person to go with the group that 
    has the lowest overall score such that we can minimize the number of times each student gets put in a group of 3.

store in pandas data frame
week#; attendance; abscence list; group assignments this week
"""


import randomgroups as RG
import random

data=RG.filereader()
weeknum=RG.weeknumgetter(data)
cumattendance=RG.cumattendancegetter(data)
prevpairs=RG.prevpairsgetter(data)


weeknum=weeknum+1
print('this week:',weeknum)
returningstudents=RG.takeattendance(cumattendance)
attendance=RG.getnewnames(returningstudents ,cumattendance)
for n in attendance:
    if n not in cumattendance:
        cumattendance.append(n)
if len(attendance)%2==1:
    attendance.append('join another group')
    oddoneout=random.randrange(1,int(1+((len(attendance)-1)/2)))
    print()
    print()
    print('the odd person out must join group # ',oddoneout,'from the list')
input(prevpairs)
partialcomp=RG.stuchecker(attendance, prevpairs)
input(partialcomp)

num_perm=int(input('how many permutations should we try?'))
attendance_order_permutations=list(RG.quickperm(attendance,num_perm))
print('the length of the possible is')
input(len(attendance_order_permutations))
countdown=len(attendance_order_permutations)-1
weeksgroups=RG.findweekspartners(attendance_order_permutations[countdown],prevpairs,countdown)
# input(attendance_order_permutations[countdown])
while weeksgroups=='bad group':
    countdown=countdown-1
    # if countdown%1000==0:
        # input('press enter to continue')
    weeksgroups=RG.findweekspartners(attendance_order_permutations[countdown],prevpairs,countdown)
if weeksgroups=='none':
    import sys
    input('you are out of weeks. enter to exit')
    sys.exit()
for n in weeksgroups:
    prevpairs.append(n)
if len(attendance_order_permutations)<num_perm:
    input('we found a unique set of groups after scanning through'+str(len(attendance_order_permutations)-countdown)+'permutations')
else:
    input('we found a unique set of groups after scanning through'+str(num_perm-countdown)+'permutations')
print('for week #',weeknum)
if 'join another group' in attendance:
    attendance.remove('join another group')
print('this weeks attendance was:',attendance)
print('this weeks groups will be:',weeksgroups)
print('all pairs to date:',prevpairs)
print('cumulative list of all students to come to class:',cumattendance)
input('enter to exit')
filelineitem=[weeknum,attendance,weeksgroups,prevpairs,cumattendance]
outfile=open('studentdata.txt', 'a')
outfile.write('\n'.join(list(map(str,filelineitem)))+'\n')
outfile.close()