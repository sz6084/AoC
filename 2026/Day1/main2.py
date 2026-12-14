## PART ONE ##
import pathlib

base_path = pathlib.Path(__file__).parent.resolve()
lines = (base_path / "exinput.txt").read_text().split("\n")

lines.sort()
run=0
runStart=0
numsRun=[]
for i in range(len(lines)):
    if(lines[i]!=lines[i-1]):
        numsRun.insert(0, int(lines[i-1]))
        run=0
    run+=1
print(numsRun[0]*numsRun[1]*numsRun[2])