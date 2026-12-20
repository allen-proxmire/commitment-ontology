"""Gauge-dependent boundary map and finite transfer determinant ratio."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm
from numpy.linalg import norm,svd,solve,slogdet
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'relations_without_ring'))
from spacetime import kernel,polar,M,B


def data(kind,amp):
    h,g=kernel(6,kind,amp,True,'mixed')
    x=g@h
    beta=np.kron(B,np.eye(len(x)//4))
    identity=np.eye(len(x))
    # Split X into W and beta(D_t+T) directly.
    w=(x+x.conj().T)/2
    dt_t=beta@(x-w)
    dt=(dt_t-dt_t.conj().T)/2
    th=(dt_t+dt_t.conj().T)/2
    transfer=np.block([[w,-dt+th],[dt+th,-w]])
    u=np.block([[identity,beta],[identity,-beta]])/np.sqrt(2)
    rotated=u@transfer@u.conj().T
    target=np.block([[0*x,x],[x.conj().T,0*x]])
    assert norm(rotated-target)<1.e-10
    l,s,r=svd(x,full_matrices=False)
    v=l@r
    decay=u.conj().T@np.vstack([-v,identity])/np.sqrt(2)
    assert norm(transfer@decay+decay@(r.conj().T@(s[:,None]*r)))<1e-10
    a,b=np.split(decay,2)
    predicted=-2*M*(np.linalg.inv(polar(h,g))-identity/(2*M))@beta
    assert norm(a-predicted@b)<1e-10
    # Check the useful case where the kinetic and mass-lift operators do not commute.
    if amp!=0:
        print(kind,'boundary source residual %.5g commutator norm %.5g'%(
            norm(a-predicted@b),norm(w@dt_t-dt_t@w)))
    return x,l,s,r,rotated


def compare(kind):
    data0=data(kind,0)
    data1=data(kind,.21)
    def logs(data,length):
        x,l,s,r,rotated=data
        eye=np.eye(len(x))
        if length is None:
            return np.nan,slogdet(eye+l@r)[1]
        logref=np.sum(np.logaddexp(length*s,-length*s)-np.log(2))
        v=(l*np.tanh(length*s))@r
        logratio=slogdet(eye+v)[1]
        if length<=2:
            # Independently propagate c(0)=d(0) or d(0)=0 to c(length)=0.
            p=expm(rotated*length)
            cc,cd=np.split(p[:len(x)],2,axis=1)
            assert abs(slogdet(cc)[1]-logref)<2.e-9
            assert abs(slogdet(cc+cd)[1]-logref-logratio)<2.e-9
            assert norm(solve(cc,cd)-v)<1.e-8
        return logref,logratio
    print('kind length field-induced log changes: full reference ratio')
    for length in (.5,1.,2.,4.,8.,16.,32.,64.,None):
        ref,ratio=np.array(logs(data1,length))-np.array(logs(data0,length))
        if length is None:
            print(kind,'infinite ratio',ratio)
            assert abs(prev-ratio)<1.e-9
        else:
            print(kind,length,'%.10g %.10g %.10g'%(ref+ratio,ref,ratio))
        prev=ratio


if __name__=='__main__':
    for kind in 'CQ':
        compare(kind)
