"""
Weekly Random Group generator
By Isaac Young
03-26-2017

program written to satisfy the need to assign random groups each week that do not repeat throughout the semester. 

step 1: using a list of all different students that have attended lab to date, take attendance then add new students who have not attended lab in previous weeks. Add the new students to the list of all students who have ever attended the lab
step 2: if the attendance list is an odd number of students. add a fake student to the list for picking random groups then have the person with the fake student join another random group.
step 3: using the current week's attendance (with or without the fake student), use the round robin tournament algorithm to generate a set of all possible different weeks where # of different weeks is n minus 1.
step 4: pick a random week from step 2 such that no 2-person group used in previous weeks is repeated
step 5: return the following: 
    1. this week's group assignments: a random week from the set of all weeks such that it does not repeat any pairing from any previous week. 
    2. an updated set of all group assignments used thus far since the beginning of the semester
    3. This week's attendance list.
    4. an updated list of all students that have ever attended the lab.
    5 week number

"""

#function that opens a file called studentdata.txt 
def filereader():
    errco=0
    while errco==0:
        try:
            with open('studentdata.txt','r') as infile:
                allprevdata=list(infile)
            infile.closed
            errco=1
        except:
            outfile=open('studentdata.txt','w')
            outfile.close
            continue
        
        return allprevdata
def weeknumgetter(allprevdata):
    if allprevdata==[]:
        weeknum=0
    else:
        selecteddata=[]
        for n in range(-5,0,1):
            selecteddata.append(allprevdata[n])
        weeknum=int(selecteddata[0])
    return weeknum

def cumattendancegetter(allprevdata):
    if allprevdata==[]:
        cumattendance=[]
    else:
        selecteddata=[]
        for n in range(-5,0,1):
            selecteddata.append(allprevdata[n])
        import ast
        cumattendance=ast.literal_eval(selecteddata[-1])
    return cumattendance
    
def prevpairsgetter(allprevdata):
    if allprevdata==[]:
        prevpairs=[]
    else:
        selecteddata=[]
        for n in range(-5,0,1):
            selecteddata.append(allprevdata[n])
        import ast
        prevpairs=ast.literal_eval(selecteddata[-2])
    return prevpairs


#function that will compare a list of groups to find an identical copy to [['a', 'b'], ['c', 'd'], ['join another group', 'e'], ['f', 'g']]

def group_copy_finder(inputgrouplist,referencelist):
    # referencelist=[['a', 'b'], ['c', 'd'], ['join another group', 'e'], ['f', 'g']]
    if referencelist==[]:
        input('this ref list is empty, press enter to continue')
        return "this aint identical"
    for n in inputgrouplist:
        if n not in referencelist and [n[1],n[0]] not in referencelist:
            return "this aint identical"
    # input('woohoo we found the copy! press enter to continue')
    return "this is identical"
# group_copy_finder([['c', 'g'], ['d', 'h'], ['b', 'e'], ['a', 'f']],[['d', 'h'], ['g','c'], ['b', 'e'], ['a', 'f']])


#given list of unique names with an even numbered list, returns a matrix of pairings for n-1 weeks where n is length of list
def roundrobinmaker(fulllist):
    if len(fulllist)%2==1:
        input('there was a critical error in the round robin algorithm enter to continue')
        return 'error roundrobin'
    matrix=list()
    splitset=listsplitter(fulllist)
    mergedset=splitsetmerger(splitset)
    matrix.append(mergedset)
    for n in range(int(len(fulllist)-2)):
        splitset=rotater(splitset)
        mergedset=[]
        mergedset=splitsetmerger(splitset)
        matrix.append(mergedset)
    # import random
    # for n in matrix:
    #     print(n)
    #     # input('press enter to continue')
    #     group_copy_finder(n)
        # random.shuffle(n)
    return(matrix)

#split fulllist into 2: set1 and set2
def listsplitter(fulllist):
    set1=[]
    set2=[]
    for n in range(int(len(fulllist)/2)):
        set1.append(fulllist[n])
        set2.append(fulllist[-n-1])
    set2.reverse()
    returnset=[set1,set2]
    return returnset

# fix the 0th item in set1 and rotate all others clockwise by 1
def rotater(splitset):
    toprowendperson=splitset[0][-1]
    bottomrowfrontperson=splitset[1][0]
    splitset[0].remove(toprowendperson)
    splitset[0].insert(1,bottomrowfrontperson)
    splitset[1].remove(bottomrowfrontperson)
    splitset[1].append(toprowendperson)
    return(splitset)

#takes a split set of two lists of equal length and pairs the nth value from each set returns a list of pairs
def splitsetmerger(splitset):
    mergedgroups=[]
    for n in range(int(len(splitset[0]))):
        mergedgroups.append([splitset[0][n],splitset[1][n]])
    return mergedgroups

#checks to see if a group is in a matrix of lists of groups, returns a new matrix containing only the rows of the original matrix where the group was not contained
def checkforgroup(matrix,group):
    listn=[]
    for n in matrix:
        if group not in n and [group[1],group[0]] not in n:
            listn.append(n)
    return listn

#given a *matrix* of list of groups, returns a *new_matrix* containing only the rows of the original *matrix* where all of the groups in the list *all_groups* are not used
def checkforallgroups(matrix,all_groups):
    new_matrix=list()
    for n in matrix:
        new_matrix.append(n)
    for n in all_groups:
        new_matrix=checkforgroup(new_matrix,n)
    if len(new_matrix)==0:
        #print('there are not possible combinations where no one will have a repeat partner')
        return 'none'
    else:
        return new_matrix
#this function takes a list, and outputs a new list of all possible permutations in order of the inputed list only retreives 50 different permuations for the sake of speed.
def quickperm(inlist,memlimit):
    count_limiter=1
    N = len(inlist)
    p = list(range(0, N+1))
    i = 1
    outlist=[]
    outlist.append(str(inlist))
    while i < N:
        p[i] -= 1
        if i % 2 == 1:
            j = p[i]
        else:
            j = 0
        inlist[j], inlist[i] = inlist[i], inlist[j]
        outlist.append(str(inlist))
        count_limiter+=1
        if count_limiter==memlimit:
            break
        i = 1
        while p[i] == 0:
            p[i] = i
            i += 1
    import ast
    newint=0
    for n in outlist:
        outlist[newint]=ast.literal_eval(n)
        newint+=1
    return(outlist)


#given an *attendance* list, prints a combination of groups (*todayspartners*) where no one has a repeat partner then edits the list of previous groups (*prvgroups*) to include chosen set of groups
def findweekspartners(attendance,prvgroups,countdown):
    if countdown==-1:
        print('unable to find a set of groups that satisfies rules to have one partner per week')
        return 'none'
    matrixallposspairs=roundrobinmaker(attendance)
    legalweeks=checkforallgroups(matrixallposspairs,prvgroups)
    if legalweeks=='none':
        return 'bad group'
    import random
    todayspartners=legalweeks[random.randrange(len(legalweeks))]

    return todayspartners

#from the total list of all students to come to class, populates a list of those students who attended this week.
def takeattendance(masterstudentlist):
    attendancelist=list()
    student=''
    everyonehere=input('is everyone here? y/n')
    if everyonehere=='y':
        for n in masterstudentlist:
            attendancelist.append(n)
        return attendancelist
    for n in masterstudentlist:
        print(n)
        student=input("is he or she present? y/n")
        print()
        if student=='y':
            attendancelist.append(n)
    return attendancelist

#adds names of students who are coming to class this week for the first time to this week's attendance
def getnewnames(weeksfullattendance,masterstudentlist):
    namq=0
    while namq!='end':
        namq=input("Enter name of new student to add to list. type 'end' when finished")
        while namq in masterstudentlist or namq in weeksfullattendance:
            namq=input('sorry but you must enter a unique name for each student. try again')
        if namq!='end':
            weeksfullattendance.append(namq)
            masterstudentlist.append(namq)
    return weeksfullattendance
    
#make a function which extracts out groups where a particular student was a member
def groupextractor(student_name, prvgroups):
    retlist=[]
    for n in prvgroups:
        if student_name in n:
            # input('that worked')
            retlist.append(n)
    return retlist

#make a function, given a student name, returns a list of all of that student's previous partners
def prevpartnerlistmaker(student_name,retlist):
    prevpartners=[]
    allgroups=groupextractor(student_name,retlist)
    for m in allgroups:
        for k in m:
            if k!=student_name:
                prevpartners.append(k)
    print('for attending student named: '+str(student_name)+', they have already been with the following students:'+str(prevpartners))
    return prevpartners

"""
make a function which takes attendance list and list of previous groups returns dictionary of three lists of students:
        1. group of orphans with no possible partners.
        2. group of pairs of all those students who have only 1 possible partner
        3. lsit of students remaining who have not been paired.
"""
def stuchecker(attendance,prvgroups):
    orphans=[]
    singlets=[]
    remainder=[]
    copyattendance=attendance.copy()
    for n in copyattendance:
        prevpartners=[]
        # input(n)
        allgroups=groupextractor(n,prvgroups)
        prevpartners=prevpartnerlistmaker(n,allgroups)
        if len(prevpartners)+2==len(attendance):
            for k in attendance:
                # if n=='3':
                    # input(k)
                    # input(prevpartners)
                    # input(n)
                    # input(allgroups)
                if k not in prevpartners:
                    if k!=n:
                        if [k,n] not in singlets:
                            if[n,k] not in singlets:
                                # input("adding ")
                                singlets.append([n,k])
                                try:
                                    copyattendance.remove(k)
                                except:
                                    continue
                                # allgroups.append([n,k])
        elif len(prevpartners)+1==len(attendance):
            orphans.append(n)
    for n in attendance:
        escape=False
        if n in orphans:
            # input('n in orphans')
            continue
        if n in remainder:
            # input('n in remainder')
            continue
        for m in singlets:
            # input(m)
            if n in m:
                print(n)
                print(m)
                # input('n in m')
                escape=True
                continue
        if escape==True:
            continue
        remainder.append(n)
    return {'orphans':orphans,'singlets':singlets,'unpaired students':remainder}

prevgroups=[['g', 'd'], ['f', 'c'], ['e', 'b'], ['a', 'join another group'], ['f', 'join another group'], ['a', 'g'], ['b', 'c'], ['e', 'd'], ['a', 'e'], ['d', 'join another group'], ['b', 'f'], ['c', 'g'], ['a', 'f'], ['e', 'c'], ['d', 'b'], ['a', 'd'], ['g', 'b'], ['join another group', 'c'], ['f', 'e'], ['c', 'd'], ['g', 'f'], ['e', 'join another group'], ['b', 'a'], ['f', 'd'], ['c', 'a'], ['join another group', 'b'], ['g', 'e'], ['7', 'c'], ['8', 'f'], ['3', '2'], ['6', 'b'], ['join another group', 'g'], ['5', 'a'], ['e', '1'], ['4', 'd'], ['1', 'join another group'], ['f', '7'], ['e', '2'], ['d', '3'], ['g', '8'], ['b', '5'], ['a', '4'], ['c', '6'], ['e', '5'], ['g', '6'], ['1', 'c'], ['b', '4'], ['join another group', '8'], ['f', '3'], ['d', '2'], ['a', '7'], ['4', 'e'], ['c', '8'], ['7', 'join another group'], ['5', 'g'], ['6', 'a'], ['1', 'd'], ['2', 'f'], ['3', 'b'], ['6', 'f'], ['8', 'e'], ['4', 'c'], ['5', 'd'], ['join another group', '2'], ['7', 'b'], ['3', 'g'], ['1', 'a'], ['3', 'join another group'], ['d', '7'], ['b', '1'], ['2', 'c'], ['e', '6'], ['a', '8'], ['f', '5'], ['g', '4'], ['8', 'b'], ['7', 'g'], ['6', 'd'], ['a', '2'], ['1', 'f'], ['join another group', '4'], ['3', 'e'], ['5', 'c'], ['8', '5'], ['2', '7'], ['3', '4'], ['join another group', '6'], ['8', '1'], ['4', '5'], ['6', '2'], ['3', '7']]

attendance=['a', 'b', 'c', 'd', 'e', 'f', 'g', '1', '2', '3', '4', '5', '6', '7', '8','join another group']

print(stuchecker(attendance,prevgroups))
