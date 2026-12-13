o=open;from os import*;h=getenv
chdir(h('MAKEFUN_INPUT_DIR','/input'));n,=listdir();x=o(n).__next__;z=''
for _ in[0]*int(x()):
 r,c=map(int,x().split());g='#'.join(x()[:-1]for _ in[0]*r);i=g.index;f={i('S')};e=i('E');v={*f};d=0
 while e not in f and f:f={y for p in f for y in(p-1,p+1,p-c-1,p+c+1)if 0<=y<len(g)and g[y]!='#'}-v;v|=f;d+=1
 z+=f'{d*(e in f)or-1}\n'
o(h('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w').write(z)