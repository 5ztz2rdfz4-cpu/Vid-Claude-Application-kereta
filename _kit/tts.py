import re,sys,os
s=open(os.path.join(sys.argv[1],"vo.txt")).read().strip()
print(re.sub(r"\{([^|}]+)\|([^}]+)\}", r"\2", s))
