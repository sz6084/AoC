## PART ONE ##
import pathlib

base_path = pathlib.Path(__file__).parent.resolve()
path = (base_path / "input.txt").read_text()

letters = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
prevIndex=0
dist=0
for char in path:
    #print(print(char,"-",list(letters.keys())[list(letters.values()).index(prevIndex)]))
    raw_dist=letters[char]-prevIndex
    #print("raw dist: ",raw_dist)
    if(raw_dist<=0):
        dist+=6-abs(raw_dist)
    else:
        dist+=raw_dist
    prevIndex=letters[char]
    #print("dist: ",dist)
print(dist)

## PART TWO ##
path = (base_path / "exinput_pt2.txt").read_text()
longestPath = path[0]

for i in range(len(path)):
    print(path[i])
    nextIndex=path[i+1:].find(path[i])
    if(nextIndex):
        longestPath+=path[nextIndex]
        path = path[:nextIndex]+path[nextIndex+1:]
print(longestPath)