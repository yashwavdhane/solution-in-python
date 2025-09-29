'''A toy store is preparing for a high-profile visit from an international client. 
The store’s primary display shelf contains N toys arranged in a single row, each with a unique height. 
Due to frequent customer interactions and careless placement, the toys have become disordered. 
To ensure the display is perfect, the shop manager wants to organize the toys in non-decreasing order of height before the visit.
However, the shelf design restricts movement — the manager can only swap two directly adjacent toys at a time (i.e., the toy at position i can be swapped only with the toy at position i+1). 
Each such swap is considered one move. The sorting process must be carried out in passes, where in each pass, the manager goes through the shelf from left to right and swaps any out-of-order adjacent toys. 
The manager is allowed to make at most K passes. If a pass completes without any swaps, the shelf is considered sorted, and the process should stop early.
Your task is to simulate this sorting process. For each pass, display which swaps were made and the shelf’s state after the pass. 
If no swaps occur during a pass, indicate that the shelf is already sorted and stop further passes. 
After sorting ends (either early or after all K passes), print the total number of swaps made, the final arrangement of toys, and a status indicating whether the shelf was successfully "Sorted" or remains "Unsorted".'''
shelf=[]
dshelf=[]
a = int(input("Enter the no. of Toys:-"))
for x in range(0,a):
    b = int(input("Height of Toys Respectively:-"))
    shelf.append(b)
    dshelf.append(b)
print("original shelf:-",shelf)
p = dshelf.sort()
if(shelf==dshelf):
    print("already sorted !")
else:
    c = int(input("Enter no. of Passes:-"))
    move = 0
    for i in range(0,c):
        for j in range(0,a-1-i):
            if(shelf[j]>shelf[j+1]):
                temp = shelf[j]
                shelf[j] = shelf[j+1]
                shelf[j+1] = temp
                move = move+1
        print(f"shelf after {i+1} pass:-{shelf}")       
    print("Moves taken:-",move)
    initial = shelf
    print("sorted shelf(according to passes):-",initial)
    if(c>=a):
        print(f"Sorted in :- only {a-1} passes")
    swap = 0
    for x in range(0,a):
        for y in range(0,a-1-x):
            if(shelf[y]>shelf[y+1]):
                temp = shelf[y]
                shelf[y] = shelf[y+1]
                shelf[y+1] = temp
                swap = swap+1
    swap = move + swap
    print("Moves taken for final arrangement:-",swap)
    final = shelf
    print("Final arrangement of toys:-",final)
    if(move == swap):
        print("Status:- Sorted Successfully!")
    else:
        print("Status:- Sorted Unsuccessfully!")
