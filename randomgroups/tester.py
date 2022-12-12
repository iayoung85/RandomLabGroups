# -*- coding: utf-8 -*-
"""
Created on Mon Dec  5 15:26:43 2022

@author: Isaac Young
"""

#!/usr/bin/env python

#
# This is a Python implementation of the QuickPerm algorithm described by Phillip Paul Fuchs at http://www.quickperm.org 
# that generates all permutations of a list without using recursion.
#
import time
start_time=time.time()
import randomgroups as RG

alluniqueweeks=[]
attendance = ['a', 'b', 'c','d','e','f','g','h','i','j']
# attendanceii = ['a', 'b', 'c','d','e','f','g','h','i','j','k','L']
# tourney=RG.roundrobinmaker(attendance)
# print('this is the original tourney')
# for n in tourney:
#     print(n)
#     alluniqueweeks.append(n)

#takes an attendance list, puts the first name in the list in last position.
def attendanceswapper(attendance):
    
    lastitem=attendance[len(attendance)-1]
    retlist=list()
    retlist.append(lastitem)
    for n in range(len(attendance)-1):
        retlist.append(attendance[n])
    return retlist

# newatt=attendanceswapper(attendance)
# newtourney=RG.roundrobinmaker(newatt)

#takes a cumulative set of all unique weeks, inputs a new set of proposed weeks and 
#parses through the data to figure out what weeks in the proposed set are new and 
#adds the new weeks to a set of all unique weeks
def add_to_unique_weeks_list(newtourney,alluniqueweeks):
    # print()
    # print('this is the new tourney')
    if alluniqueweeks==[]:
        for n in newtourney:
            # print(n)
            alluniqueweeks.append(n)
    # for n in newtourney:
    #     print(n)
    # input('press enter')
    for n in range(len(newtourney)):
        # input('comparing week #' + str(n+1) +'of new tourney to each item in the unique weeks list')
        # print()
        for m in range(len(alluniqueweeks)):
            # print('week #'+str(n+1)+'compared to item #'+str(m+1)+'of the unique weeks list')
            # print('newtourney week #'+str(n+1)+' arrangment:'+str(newtourney[n]))
            # print('uniqueweeks item #'+str(m+1)+' arrangment:'+str(alluniqueweeks[m]))
            # print()
            # input('ready to compare? press enter')
            copyresult=RG.group_copy_finder(newtourney[n], alluniqueweeks[m])
            # print(copyresult)
            if copyresult=='this is identical':
                # input('not adding this week to the set. it already exists')
                break
            elif m==len(alluniqueweeks)-1:
                alluniqueweeks.append(newtourney[n])
                # input('adding this week to the set, it is new!')
            else:    
                continue
            # print()
    
    # print('...')
    # print('...')
    # print('the total number of unique weeks found in comparing the two tourneys is:' + str(len(alluniqueweeks)))
    # input('press enter to list all uqnique weeks')
    # for n in alluniqueweeks:
    #     print(n)
    return alluniqueweeks
growth_of_uniqueweeks=[]
# add_to_unique_weeks_list(newtourney,alluniqueweeks)
fullperm=RG.quickperm(attendance,10000000)
print(len(fullperm))
# for n in fullperm:
#     print(n)
count=0
permutations_tried=[]
for m in fullperm:
    # input(permutations_tried)
    # permutations_tried.append(['a', 'b', 'c','d','e','f','g','h','i','j'])
    if m in permutations_tried:
        # input('this permutation of attendance ('+str(m)+') was already tried')
        # index=permutations_tried.index(m)
        # input('this permutation:'+str(permutations_tried[index])+'was tried on the '+str(index)+'th attempt.')
        continue
    count+=1
    print(count)
    for n in range(len(attendance)):
        # print(attendance)
        if m in permutations_tried:
            # input('this permutation of attendance ('+str(m)+') was already tried')
            # index=permutations_tried.index(m)
            # input('this permutation:'+str(permutations_tried[index])+'was tried on the '+str(index)+'th attempt.')
            continue
        add_to_unique_weeks_list(RG.roundrobinmaker(m), alluniqueweeks)
        permutations_tried.append(m)
        # count+=1
        # print(growth_of_uniqueweeks)
        # print()
        # print('the attendance was')
        # input(m)
        m=attendanceswapper(m)
        # print('and was changed to')
        # input(m)
        # print()
        if growth_of_uniqueweeks==[]:
            growth_of_uniqueweeks.append([len(alluniqueweeks),count-1])
        elif growth_of_uniqueweeks[-1][0]<len(alluniqueweeks):            
            print('new groups were found on the '+str(count-1)+'th round of fullperm')
            growth_of_uniqueweeks.append([len(alluniqueweeks),count-1])

# input(growth_of_uniqueweeks)
# input('new unique weeks were detected a total of '+str(len(growth_of_uniqueweeks))+' times')
# input('a total of ' + str(len(alluniqueweeks))+' unique weeks were found')
for n in alluniqueweeks:
    print(n)
endtime=time.time()
print(endtime-start_time)