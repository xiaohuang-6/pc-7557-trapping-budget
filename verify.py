"""Checks for the shell budget and the endpoint conditions. Standard Python 3."""
import math

ROOT=4**(2/3)/math.sqrt(3)
PEAK=math.sqrt(3)*2/3
def compact(r,t):
    x=1.5*t
    return r*r*x*x/(1+x*x)**(4/3)

def roots(r):
    # t is the positive time remaining to bounce.
    if r<=ROOT:
        return None
    def root(lo,hi,rising):
        for _ in range(65):
            mid=(lo+hi)/2
            if (compact(r,mid)<1)==rising:
                lo=mid
            else:
                hi=mid
        return .5*(lo+hi)
    return root(0,PEAK,True),root(PEAK,1+r**3,False)

def budget(r):
    exit_,entry=roots(r)
    def simpson(f,n=4096):
        # Composite Simpson rule on log(time until bounce).
        u,v=math.log(exit_),math.log(entry)
        h=(v-u)/n
        def g(i):
            t=math.exp(u+i*h)
            return t*f(t)
        return h/3*(g(0)+g(n)+sum((2 if i%2==0 else 4)*g(i) for i in range(1,n)))
    R=lambda t:r*(1+2.25*t*t)**(1/3)
    beta=lambda t:3*r*r*(1+2.25*t*t)**(-4/3)
    assert beta(exit_)>1 and beta(entry)<1
    weighted=simpson(lambda t:beta(t)/R(t))
    predicted=simpson(lambda t:compact(r,t)/R(t))
    den=simpson(lambda t:1/R(t))
    assert abs(weighted-predicted)<1e-9*weighted
    assert weighted>den
    print('shell',r,'entry',-entry,'exit',-exit_,'exit beta',beta(exit_),
          'weighted beta',weighted/den,'relative budget residual',abs(weighted/predicted-1))

def endpoints():
    # Minkowski coordinates centered at merger. The test functions are local
    # sign diagrams for F, not global self-consistent matter solutions.
    v=.25
    for t in [-.04,-.01,-.0025]:
        # F=(x-vt)^2+t^3 is a timelike cusp.
        for sign in [-1,1]:
            x=v*t+sign*(-t)**1.5
            assert abs((x-v*t)**2+t**3)<1e-15
            assert abs(v-1.5*sign*math.sqrt(-t))<1
        # F=x^2+t gives a spacelike fold.
        assert 1/(2*math.sqrt(-t))>1
    # One-sided sharp boundary with L=8*pi*G*R*w normalized to unity.
    # A=B-rho_q-j, D=-B-P-j. F=D*t + A*x outside, minus rho*x inside.
    rho,A,D=1.,.35,.2
    inner=D/(rho-A)
    outer=-D/A
    assert 0<inner<1 and -1<outer<0
    assert 0<=D<=min(A,rho-A)<=rho/2
    print('smooth cusp, spacelike fold and sharp boundary sign checks passed')

if __name__=='__main__':
    print('critical shell parameter',ROOT)
    for r in (1.5,2.,4.,6.,8.8):
        budget(r)
    endpoints()
