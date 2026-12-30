"""Draw the slide scenery. Run from this folder: python3 art.py, then copy the two SVG files to courses/money-management/os/img/.
The .vectorcraft files are the same drawings as editable ArtCraft sources: vectorcraft-cli convert homeplace.svg homeplace.vectorcraft"""
import math
def ridge(w,h,base,amp,seed,col,step=60):
    pts=[(x,base-amp*(.55*math.sin(x/410+seed)+.3*math.sin(x/173+seed*2.3)+.15*math.sin(x/71+seed*4.1))) for x in range(0,w+step,step)]
    d=f'M0 {h} L0 {pts[0][1]:.0f} '
    for a,b in zip(pts,pts[1:]):
        m=(a[0]+b[0])/2; d+=f'C{m:.0f} {a[1]:.0f} {m:.0f} {b[1]:.0f} {b[0]} {b[1]:.0f} '
    return f'<path fill="{col}" d="{d}L{w} {h} Z"/>'
R=lambda x,y,w,h,c,rx=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"'+(f' rx="{rx}"' if rx else '')+'/>'
P=lambda c,*p:f'<path fill="{c}" d="M'+' L'.join(f'{a} {b}' for a,b in p)+' Z"/>'
C=lambda x,y,r,c:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
svg=lambda w,h,b,t:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{t}</title>{b}</svg>'
NAVY,BRICK,GOLD,WHITE='#0A3161','#A63A2B','#E9B949','#FFFDF7'
W,H=8000,900
open('ridges.svg','w').write(svg(W,H,C(1400,410,100,'#F6C65B')+ridge(W,H,430,95,1.2,'#A9C3D6')+ridge(W,H,520,85,3.4,'#7299B5')+ridge(W,H,600,70,5.1,'#3E6C8E'),'Ridges'))
def tree(x,y,s=1,c='#2F5D4A'): return R(x-5*s,y-30*s,10*s,34*s,'#5B4030')+P(c,(x-48*s,y-26*s),(x+48*s,y-26*s),(x,y-118*s))+P('#3C7159',(x-38*s,y-76*s),(x+38*s,y-76*s),(x,y-160*s))
def win(x,y,w=34,h=46): return R(x-4,y-4,w+8,h+8,WHITE)+R(x,y,w,h,'#F7D98A')+R(x+w/2-2,y,4,h,WHITE)+R(x,y+h/2-2,w,4,WHITE)
W=9000  # room for the capitol to finish clear of the slide buttons
g=ridge(W,H,705,26,.4,'#4F7F5B')+ridge(W,H,765,18,2.2,'#386349')
# Ruth's house, porch, mailbox
x,y=980,720
g+=R(x+330,y-300,40,90,'#7C2E22')+R(x,y-190,400,190,WHITE)+P(BRICK,(x-34,y-184),(x+434,y-184),(x+340,y-300),(x+60,y-300))+P(WHITE,(x+130,y-196),(x+270,y-196),(x+200,y-276))+win(x+184,y-242,32,34)
g+=win(x+40,y-140)+win(x+110,y-140)+win(x+322,y-140)+R(x+226,y-122,54,122,NAVY)+C(x+270,y-60,4,GOLD)
g+=P('#8E3024',(x-46,y-150),(x+446,y-150),(x+420,y-186),(x-20,y-186))+''.join(R(x+k,y-150,10,150,WHITE) for k in(-30,90,206,300,422))+R(x-40,y-8,480,16,'#D9CDB4')+R(x+206,y+8,104,12,'#C6B896')
g+=''.join(R(x+k,y-50,5,44,WHITE) for k in range(-16,90,16))+R(x-26,y-54,120,6,WHITE)+''.join(R(x+k,y-50,5,44,WHITE) for k in range(312,424,16))+R(x+304,y-54,122,6,WHITE)
g+=tree(900,735,1.3)+tree(1480,742,1.1)+tree(1550,756,.8)
g+=R(790,700,12,86,'#5B4030')+'<path fill="#0A3161" d="M752 706 V676 a24 24 0 0 1 24 -24 H826 a24 24 0 0 1 24 24 V706 Z"/>'+R(832,640,8,34,BRICK)+R(832,640,24,14,BRICK)
# trees, barn
g+=''.join(tree(a,740+(a%7)*3,.7+(a%5)*.12) for a in(1850,1930,2040,2130,2820,2900,3020))
x,y=2380,735
g+=R(x,y-170,240,170,BRICK)+P('#5E6B75',(x-22,y-166),(x+18,y-236),(x+120,y-280),(x+222,y-236),(x+262,y-166))+P(BRICK,(x,y-166),(x+30,y-226),(x+120,y-262),(x+210,y-226),(x+240,y-166))+R(x+74,y-104,92,104,WHITE)+P(BRICK,(x+80,y-98),(x+90,y-98),(x+160,y-6),(x+150,y-6))+P(BRICK,(x+150,y-98),(x+160,y-98),(x+90,y-6),(x+80,y-6))+R(x+102,y-206,36,40,WHITE)
# New River Gorge style arch bridge
x,y=3260,560
g+=f'<path fill="none" stroke="#7B4A36" stroke-width="18" d="M{x+60} {y+190} Q{x+500} {y-110} {x+940} {y+190}"/><path fill="none" stroke="#7B4A36" stroke-width="10" d="M{x+100} {y+196} Q{x+500} {y-70} {x+900} {y+196}"/>'
g+=R(x-60,y-6,1120,18,'#5B3527')+''.join(R(x+k,y+10,8,max(4,(k-500)**2/1290+30),'#7B4A36') for k in range(60,960,80))
# small town: bank, shops
def shop(x,w,h,c,a): return R(x,740-h,w,h,c)+R(x-8,740-h-14,w+16,18,WHITE)+''.join(win(x+18+k*58,740-h+26,30,42) for k in range(int((w-20)//58)))+R(x+12,672,w-24,68,'#DDEAF0')+P(a,(x+4,668),(x+w-4,668),(x+w+8,694),(x-8,694))
g+=shop(4720,190,210,BRICK,NAVY)+shop(4920,150,170,'#D8A24A',BRICK)+shop(5480,170,190,'#5D7F94',GOLD)+shop(5660,200,220,'#8E3024',NAVY)
x=5110;g+=R(x,560,320,180,'#EFE6D2')+P('#EFE6D2',(x-20,556),(x+340,556),(x+160,476))+P('#C9BC9F',(x+30,546),(x+290,546),(x+160,488))+''.join(R(x+20+k*68,574,28,150,WHITE) for k in range(5))+R(x-20,554,360,14,WHITE)+R(x-20,724,360,16,'#D9CDB4')+R(x+140,630,40,96,NAVY)
g+=tree(4640,748,.8)+tree(5930,750,.9)
# capitol with gold dome
x,y=6900,735
g+=R(x-330,y-120,660,120,'#EDE4D0')+R(x-120,y-180,240,180,'#F5EEDF')+P('#F5EEDF',(x-136,y-178),(x+136,y-178),(x,y-226))+''.join(R(x-108+k*42,y-164,14,150,WHITE) for k in range(6))+''.join(R(x-310+k*38,y-92,18,60,'#6D8798') for k in range(5))+''.join(R(x+140+k*38,y-92,18,60,'#6D8798') for k in range(5))
g+=R(x-62,y-290,124,74,'#F5EEDF')+''.join(R(x-54+k*24,y-280,8,60,'#C9BC9F') for k in range(5))+f'<path fill="#D9A520" d="M{x-66} {y-290} C{x-66} {y-400} {x+66} {y-400} {x+66} {y-290} Z"/>'+R(x-10,y-400,20,30,'#D9A520')+R(x-3,y-430,6,34,'#B88512')
g+=''.join(tree(a,752,.9) for a in(6440,6500,7300,7380,7600,7800,6240,8050,8300,8380))
open('homeplace.svg','w').write(svg(W,H,g,'Homeplace to capitol'))
