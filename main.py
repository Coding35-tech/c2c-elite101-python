###Challenge #2: The aim of this challenge is, given a dictionary of people's online status, to count the number of people who are online.

###For example, consider the following dictionary:

###statuses = {
  #  "Alicia": "online",
  #  "Niani": "offline",
   # "Shavar": "online",
#}

###In this case, the number of people online is 2.

###Write a function named online_count that takes one parameter. The parameter is a dictionary that maps from strings of names to the string "online" or "offline", as seen above.

###Your function should return the number of people who are online.


from collections import Counter

statuses = {
    "Alicia": "online",
    "Niani": "offline",
    "Shavar": "online",
}

online_count = 0
for online in statuses:
    if online % 2 == 0:
        online_count +=1
print (online_count)

