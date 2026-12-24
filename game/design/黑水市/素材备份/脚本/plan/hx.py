"""Hotel building in metres. Scale 35.9 px/m on the 4200 px sheets, from the written dimensions (200'-0", 99'-3", 84'-7", 50'-0" agree; the printed scale bar does not).
Origin: axis of the main entry, line of the two lobby columns. x east, z south (street side)."""
K=35.9
G=lambda x,y:((x-858)*2/K,(y-335)*2/K)                          # reading on the half-size crop of sheet 3 (crop starts at row 1450)
U=lambda x,y:((x-14)*1.25/K-30.42,(y-1870)*1.25/K+9.64)          # reading on the 0.8 crop of sheet 5 (crop starts at 600,150)
def rect(f,a,b,c,d): return (*f(a,b),*f(c,d))
R={'hotel':[rect(G,750,210,1045,405),rect(G,830,405,887,508),rect(G,905,150,1045,210),rect(G,750,125,812,210)],
 'diner':[rect(G,435,240,575,505),rect(G,425,150,575,240)],'kitchen':[rect(G,315,15,578,150)],'drug':[rect(G,315,393,435,508)],
 'upper':[rect(U,772,1376,1012,1422),rect(U,545,1376,772,1422),rect(U,545,1422,590,1737),rect(U,150,1692,545,1737),rect(U,150,1040,197,1692),rect(U,150,995,590,1040)],
 'r203a':[rect(U,442,1068,587,1170)],'r206a':[rect(U,22,1277,150,1433)]}
def px(f,x,z): return ((x*K/2+858)*2,(z*K/2+335)*2+1450) if f==1 else (((x+30.42)*K/1.25+14)*1.25+600,((z-9.64)*K/1.25+1870)*1.25+150)
if __name__=='__main__':
    for k,v in R.items(): print(k,[tuple(round(q,2) for q in r) for r in v],[f'{r[2]-r[0]:.1f}x{r[3]-r[1]:.1f}' for r in v])
