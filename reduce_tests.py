"""Reduce existing primary-side RMS test records, without running a simulator."""
from math import isfinite, hypot, sqrt
import argparse
import json

def reduce_pair(oc,sc,turns=722/115):
    if not isfinite(turns) or turns<=0:raise ValueError('Invalid turns ratio')
    for v,i,p in (oc,sc):
        if not all(isfinite(n) and n>0 for n in (v,i,p)) or p>=v*i:
            raise ValueError('Require positive finite readings with 0 < W < VA')
    v,i,p=oc
    rc=v*v/p
    xm=v/sqrt(i*i-(p/v)**2)
    v,i,p=sc
    r=p/i**2/turns**2
    z=v/i/turns**2
    return dict(Rc_primary=rc,Xm_primary=xm,R_secondary=r,X_secondary=sqrt(z*z-r*r))

def example():
    ratio=722/115
    return reduce_pair((220,hypot(3/220,.06),3),
        (4*hypot(25/16,.4)*ratio,4/ratio,25))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--oc',nargs=3,type=float,metavar=('V','A','W'))
    parser.add_argument('--sc',nargs=3,type=float,metavar=('V','A','W'))
    args=parser.parse_args()
    if args.oc and args.sc:
        result=reduce_pair(args.oc,args.sc)
        source='supplied readings'
    elif args.oc or args.sc:
        parser.error('Supply both OC and SC triples')
    else:
        result=example()
        source='synthetic consistency check'
    print(json.dumps(dict(source=source,ohms=result),indent=2))
