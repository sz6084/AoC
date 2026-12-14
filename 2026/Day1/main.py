## PART ONE ##
import pathlib

base_path = pathlib.Path(__file__).parent.resolve()
lines = [int(x) for x in (base_path / "input.txt").read_text().split("\n")]

lines.sort()
runStart=len(lines)
numsRun={}#lines[0]:0}

for i in reversed(range(len(lines))):
    # i 20 -> 0
    if(lines[i]!=lines[i-1]):
        #print(lines[i],"!=",lines[i-1])
        numsRun[lines[i]]=runStart-i
        runStart=i
sortedRuns=sorted(numsRun, key=numsRun.__getitem__)#lambda x: x["key"])
print(sortedRuns[-1]*sortedRuns[-2]*sortedRuns[-3])
# res=list(sortedRuns)[0]*list(sortedRuns)[1]*list(sortedRuns)[2]
# print(res)

## PART TWO ##
print(sortedRuns[0]*sortedRuns[1]*sortedRuns[2])