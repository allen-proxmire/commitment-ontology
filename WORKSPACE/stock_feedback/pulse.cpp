// Finite, one-directional receiver chain and a classical intensity-feedback
// comparator. Arguments: schedule model steps/us width gain dose response lag
// (response and lag are in us). Optional last argument writes a time series.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <complex>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using C=complex<double>;
using Node=array<double,7>;
constexpr double stock=100, g=5;
int main(int argc,char **argv){
    assert(argc==9 || argc==10);
    const string which=argv[1], model=argv[2];
    const int rate=stoi(argv[3]);
    const double dt=1./rate, gamma=stod(argv[4]), gain=stod(argv[5]),
                 dose=stod(argv[6]), tau=stod(argv[7]), lag=stod(argv[8]);
    const bool trace=argc==10;
    const int delay=lround(lag*rate);
    assert(delay>=1 && tau>0 && abs(delay*dt-lag)<1e-10);
    assert(model=="plain" || model=="local" || model=="stock" || model=="instant");
    const int jobs=12;
    array<int,6> start=which=="A"?array<int,6>{0,8,32,80,96,136}:array<int,6>{0,8,64,88,104,136};
    vector<pair<int,int>> schedule;
    for(int i=0;i<6;i++)for(int h:{0,36})schedule.push_back({start[i]+h,i});
    sort(schedule.begin(),schedule.end());
    const int steps=200*rate;
    vector<C> wire(steps);
    vector<double> hub(steps+1);
    double v=.18, gap=sqrt(.0625-v*v);
    // Causal transform-limited opening pulse. An overall phase is omitted.
    double energy=0;
    for(int t=0;t<steps;t++){
        double x=(t+.5)*dt*gamma;
        wire[t]=sqrt(gamma)*v/(2*gap)*(exp((-.25+gap)*x)-exp((-.25-gap)*x));
        energy+=norm(wire[t])*dt;
    }
    assert(abs(energy-1)<1e-4);
    for(auto &y:wire)y/=sqrt(energy);
    // Between successive stations, the converted field is delayed by
    // the prescribed gap. Failed outputs never feed the next station.
    // Each buffer uses source-retarded time, so the fields need no copying.
    Node P{},R{},z{},area{},logarea{},probe{},post{},postU{};
    array<C,jobs> amp{};
    array<double,jobs> arrivals{};
    P.fill(stock);
    double success=0,fail=0,supply=0,peakU=0,peakP=0,oppose=0;
    double witness_time=0,du=0,dp=0,loss=0;
    int witness_i=-1;
    cout<<setprecision(13);
    if(trace) cout<<"us U0 U2 U3 U5 Uh P0 P2 P3 P5 Ph R0 R2 R3 R5\n";
    for(int it=0;it<steps;it++){
        Node d{},u{},logp{};
        u[6]=it>=delay?hub[it-delay]:0;
        for(int i=0;i<6;i++)u[i]=z[i]+(it>=2*delay?hub[it-2*delay]:0);
        for(int i=0;i<7;i++){
            assert(P[i]>0);
            logp[i]=log(P[i]/stock);
        }
        for(int j=0;j<jobs;j++){
            int r=it-schedule[j].first*rate;
            if(r<0)break;
            int i=schedule[j].second;
            C in=wire[r];
            d[i]+=dose*norm(in);
            arrivals[j]+=dt*norm(in);
            // Local free-share clock, or a deliberate alternate sensor.
            double N=1;
            if(model=="local" || model=="stock")N=exp(-u[i]);
            if(model=="stock")N*=P[i]/stock;
            double s=gamma*.5*N;
            C det(s,gain*(gamma*.5)*(N-1));
            C mid=(amp[j]+.5*dt*sqrt(s)*in)/(1.+.5*dt*det);
            amp[j]=2.*mid-amp[j];
            C out=-sqrt(s)*mid;
            fail+=dt*norm(in+out);
            wire[r]=out;
            if(j==jobs-1) success+=dt*norm(out);
        }
        // Instantaneous elliptic benchmark only, without optical feedback.
        if(model=="instant"){
            u[6]=accumulate(d.begin(),d.end(),0.)/(6*g);
            for(int i=0;i<6;i++)u[i]=d[i]/g+u[6];
        }
        Node next=P;
        for(int i=0;i<6;i++){
            double gapU=u[6]-u[i], ratio=logp[i]-logp[6];
            double J=g*(ratio+gapU);
            if(abs(gapU)>1e-7 && J*gapU<0 && abs(J/g)>oppose){
                oppose=abs(J/g); du=gapU; dp=ratio;
                witness_time=it*dt; witness_i=i;
            }
            next[i]-=dt*(J+d[i]); next[6]+=dt*J;
            R[i]+=dt*d[i];
            z[i]+=(-expm1(-dt/tau))*(d[i]/g-z[i]);
        }
        hub[it+1]=accumulate(z.begin(),z.begin()+6,0.)/6;
        double boundary=dt*6*g*(u[6]-logp[6]);
        next[6]+=boundary;
        supply+=boundary;
        for(int i=0;i<7;i++){
            area[i]+=dt*u[i]; logarea[i]+=dt*logp[i];
            if(it==178*rate){post[i]=P[i]-stock;postU[i]=u[i];}
            if(it>=178*rate && it<182*rate)probe[i]+=dt*(-expm1(-u[i]));
            peakP=max(peakP,abs(P[i]-stock)); peakU=max(peakU,u[i]);
        }
        if(trace && it%(rate/10)==0){
            cout<<it*dt;
            for(auto y:{u,P})for(int i:{0,2,3,5,6})cout<<" "<<y[i];
            for(int i:{0,2,3,5})cout<<" "<<R[i];
            cout<<"\n";
        }
        P=next;
    }
    double rem=0;
    for(auto y:amp)rem+=norm(y);
    loss=1-success-fail-rem;
    assert(abs(loss)<1e-8);
    double total=accumulate(R.begin(),R.end(),0.);
    assert(abs(accumulate(P.begin(),P.end(),0.)+total-7*stock-supply)<1e-7);
    // Discrete, exact integrated balance. The outer boundary pins the hub.
    double err=0;
    for(int i=0;i<7;i++){
        double rhs=0;
        for(int j=0;j<7;j++)
            rhs+=((i==j && i!=6?1.:0.)+1./6)*(R[j]+P[j]-stock)/g;
        err=max(err,abs(area[i]-logarea[i]-rhs));
    }
    assert(err<1e-7);
    if(trace)return 0;
    cout<<success<<" "<<fail<<" "<<total<<" "<<supply<<" "<<peakU<<" "<<peakP
        <<" "<<oppose<<" "<<witness_time<<" "<<witness_i<<" "<<du<<" "<<dp<<" "<<err;
    for(auto y:{R,post,postU,probe,area,logarea,P})
        for(auto item:y)cout<<" "<<item;
    for(auto item:arrivals)cout<<" "<<item;
    cout<<"\n";
}
