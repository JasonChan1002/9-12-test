def insertionS(list):
    for n in range(1,len(list)):
        x=n
        tem=list[x]
        while x>0 and tem<list[x-1]:
            list[x]=list[x-1]
            x=x-1
        list[x]=tem
    return list
def bubbleS(list):
    swap=True
    n=len(list)-1
    while swap==True and n>0:
        swap=False
        for x in range (0,n):
            if list[x]>list[x+1]:
                tem=list[x]
                list[x]=list[x+1]
                list[x+1]=tem
                swap=True
        n=n-1
    return list
def binaryS(list, term):
    first=0
    last=len(list)-1
    found=False
    while found==False and first<=last:
        mid=(first+last)//2
        if list[mid]==term:
            found=True
        else:
            if term>list[mid]:
                first=mid+1
            elif term<list[mid]:
                last=mid-1
    if found==True:
        print ("item is in the data set")
    else:
        print ("item isnt in the data set")
def linearS(list,term):
    n=len(list)-1
    found=False
    for x in range(0,n):
        if list[x]==term:
            found=True
            print ("item is found in ",x+1,"th slot")
    if found:
        print ("item is in the data set")
nlist=[12,32,51,5,2,421,64,123,3,132,5,84,23,64,85]
term=5
binaryS(insertionS(nlist),term)
