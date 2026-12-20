import glob,re
p,=glob.glob('/input/*')
print(sum(map(int,re.findall('took=(\d{1,30})ms',open(p).read()))),file=open(f'/output/{p[7:-3]}.out','w'))