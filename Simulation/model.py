"""RMS secondary-referred transformer study. All test values are scenarios."""
import math, csv
import matplotlib.pyplot as plt
V,F,N,M,I=220,50,722,115,4
a=N/M
E=V/a
X=.4
R=25/I**2
Rc=V**2/3
Xm=V/.06
def terminal(e,i,r,pf):
    s=math.sqrt(1-pf**2)
    return math.sqrt(e**2-(i*(X*pf-r*s))**2)-i*(r*pf+X*s)
def wire(n,area,turn):
    return .01724*n*turn/area*(1+.00393*55)
rp,rs=wire(N,.326,.24),wire(M,2.08,.28)
rw=rs+rp/a**2
print(f'Ratio {a:.4f}, ideal RMS {E:.3f} V, Bpk {V/(4.44*F*N*.00125):.3f} T')
print(f'75 C winding resistances {rp:.4f}, {rs:.4f} ohm; predicted copper loss {16*rw:.3f} W')
print(f'Window needed {(N*.326+M*2.08)/.35:.1f} mm2')
print(f'OC primary {V} V, {math.hypot(V/Rc,V/Xm):.4f} A, 3 W')
print(f'SC primary {I*math.hypot(R,X)*a:.3f} V, {I/a:.4f} A, 25 W (shunt neglected)')
fig,ax=plt.subplots(1,2,figsize=(11,4.8),layout='constrained')
with open('Results/load.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['scenario','pf_lag','A','V','reg_pct','eff_pct','copper_W'])
    for label,r,color in [('Reported loss scenario',R,'#b44e25'),('Proposed winding',rw,'#007670')]:
        for pf,ls in [(1,'-'),(.8,'--')]:
            rows=[]
            for k in range(101):
                i=k*I/100
                v=terminal(E,i,r,pf)
                p=v*i*pf
                rows.append((i,v,100*(E/v-1),100*p/(p+3+r*i*i),r*i*i))
                w.writerow([label,pf,*rows[-1]])
            print(label,pf,rows[-1])
            for axis,j in zip(ax,[1,3]):
                axis.plot([row[0] for row in rows],[row[j] for row in rows],ls,color=color,label=f'{label}, PF {pf}')
assert 28.7<terminal(E,4,R,1)<28.8 and rw<R
for axis,title in zip(ax,['Terminal voltage (V RMS)','Efficiency (%)']):
    axis.set(xlabel='Secondary current (A)',title=title)
    axis.grid(alpha=.2)
ax[1].legend(fontsize=8)
fig.suptitle('MagnaCore-MK10   /   Calculated load response at 220 V, 50 Hz')
fig.savefig('Results/curves.png',dpi=170)
with open('equivalent.cir','w') as f:
    f.write(f"""MagnaCore linear equivalent, assumed 220 Vrms and 50 Hz
Vline p 0 SINE(0 {V*math.sqrt(2)} 50)
Rcore p 0 {Rc}
Lmag p 0 {Xm/(2*math.pi*F)}
Edown s 0 p 0 {1/a}
Freflect p 0 Edown {-1/a}
Rcu s m {R}
Lleak m out {X/(2*math.pi*F)}
Rload out 0 {terminal(E,4,R,1)/4}
.tran 0 210m 0 10u
.meas tran Vout RMS V(out) FROM 100m TO 200m
.meas tran Iout RMS I(Rload) FROM 100m TO 200m
.meas tran Pin AVG -V(p)*I(Vline) FROM 100m TO 200m
.end
""")
