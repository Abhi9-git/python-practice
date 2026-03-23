song="hai phek da na lodha gussa kam kara thoda chudi phoot jayi ho mann rooth jayi tohra raja ji ke dilwa toot jayi tohra balamu ke dilwa toot jayi"

freqdic= {}

songList=song.split(' ')

for w in songList:
    if w in freqdic:
        freqdic[w]+=1
    else:
        freqdic[w]=1

x=set(freqdic.values())
temp=[]
fdic={}
for n in x:
    for w in freqdic:
        if freqdic[w]==n:
            temp.append(w)
    fdic[n]=temp
    temp=[]

print(fdic.items())

