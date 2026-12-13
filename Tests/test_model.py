import csv,math,re,unittest
from pathlib import Path
from Tools.reduce_tests import example,reduce_pair

class Transformer(unittest.TestCase):
    def test_inverse(self):
        result=example()
        for key,target in zip(('Rc_primary','Xm_primary','R_secondary','X_secondary'),
                              (220**2/3,220/.06,25/16,.4)):
            self.assertAlmostEqual(result[key],target)
    def test_impossible(self):
        for row in [(1,1,2),(1,1,1),(0,1,1),(2,0,1),(2,3,float('nan'))]:
            with self.assertRaises(ValueError):reduce_pair(row,(7,1,1))
            with self.assertRaises(ValueError):reduce_pair((7,1,1),row)
    def test_sweep(self):
        with open('Results/load.csv') as f:rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),404)
        for row in rows:
            v,i,pf,cu,eta,reg=(float(row[k]) for k in ('V','A','pf_lag','copper_W','eff_pct','reg_pct'))
            self.assertAlmostEqual(v*(1+reg/100),220*115/722)
            self.assertAlmostEqual(eta*(v*i*pf+cu+3),100*v*i*pf)
            if row['scenario'].startswith('Reported'):
                drop=complex(25/16,.4)*complex(pf,-math.sqrt(1-pf*pf))*i
                self.assertAlmostEqual(abs(v+drop),220*115/722)
        log=Path('Results/equivalent.log').read_text()
        for channel,expect,tol in [('vout',float(rows[100]['V']),.01),('iout',4,.002),('pin',float(rows[100]['V'])*4+28,.1)]:
            measured=float(re.search('^'+channel+r': .*?=([\d.]+)',log,re.M)[1])
            self.assertAlmostEqual(measured,expect,delta=tol)
