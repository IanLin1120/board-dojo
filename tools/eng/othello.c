/* 黑白棋引擎：位元棋盤、樣式評估（自我對弈訓練出來的權重）、PVS＋置換表、殘局算到底。
   原生：gcc -O3 -march=native -DNATIVE othello.c -o ot -lm；網頁：zig cc -target wasm32-freestanding（見 build.sh） */
typedef unsigned long long U; typedef unsigned int u32; typedef signed char i8;
#ifdef NATIVE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e3+t.tv_nsec/1e6;}
#define EX
#else
__attribute__((import_module("env"),import_name("now"))) double now(void);
#define EX __attribute__((visibility("default")))
void*memset(void*d,int c,__SIZE_TYPE__ n){char*p=d;while(n--)*p++=c;return d;}
void*memcpy(void*d,const void*s,__SIZE_TYPE__ n){char*p=d;const char*q=s;while(n--)*p++=*q++;return d;}
#endif
#define POP __builtin_popcountll
#define CTZ __builtin_ctzll
static inline U mob(U P,U O){U m=O&0x7e7e7e7e7e7e7e7eULL,e=~(P|O),r=0,f;
#define D(S,M) f=M&(S(P));f|=M&(S(f));f|=M&(S(f));f|=M&(S(f));f|=M&(S(f));f|=M&(S(f));r|=S(f);
#define L1(x) ((x)<<1)
#define R1(x) ((x)>>1)
#define L8(x) ((x)<<8)
#define R8(x) ((x)>>8)
#define L7(x) ((x)<<7)
#define R7(x) ((x)>>7)
#define L9(x) ((x)<<9)
#define R9(x) ((x)>>9)
 D(L1,m)D(R1,m)D(L8,O)D(R8,O)D(L7,m)D(R7,m)D(L9,m)D(R9,m) return r&e;}
static inline U flip(int s,U P,U O){U x=1ULL<<s,m=O&0x7e7e7e7e7e7e7e7eULL,r=0,f;
#define F(S,M) f=M&(S(x));f|=M&(S(f));f|=M&(S(f));f|=M&(S(f));f|=M&(S(f));f|=M&(S(f));if(S(f)&P)r|=f;
 F(L1,m)F(R1,m)F(L8,O)F(R8,O)F(L7,m)F(R7,m)F(L9,m)F(R9,m) return r;}
/* ---- 樣式 ---- */
#define NPH 6
#define NI 46
static const int SZ[12]={10,9,8,8,8,8,7,6,5,4,10,0}; /* 邊＋2X、角3x3、第2,3,4行、對角8,7,6,5,4、角2x5 */
static int OFF[12],TOT; static i8 pat[NI][10]; static int pk[NI],pn[NI],np; static i8 W[NPH][350000]; static int P3[11];
static void addp(int k,int n,const int*q){for(int t=0;t<8;t++){int c[10];for(int i=0;i<n;i++){int r=q[i]>>3,f=q[i]&7,a;if(t&1)f=7-f;if(t&2)r=7-r;if(t&4){a=r;r=f;f=a;}c[i]=r*8+f;}int dup=0;for(int j=0;j<np&&!dup;j++)if(pk[j]==k){int s=1;for(int i=0;i<n&&s;i++){int h=0;for(int z=0;z<n;z++)if(pat[j][z]==c[i])h=1;s=h;}dup=s;}if(dup)continue;pk[np]=k;pn[np]=n;for(int i=0;i<n;i++)pat[np][i]=c[i];np++;}}
static void init(void){if(np)return;P3[0]=1;for(int i=1;i<11;i++)P3[i]=P3[i-1]*3;
 int a[10]={0,1,2,3,4,5,6,7,9,14},b[9]={0,1,2,8,9,10,16,17,18},c2[8]={8,9,10,11,12,13,14,15},c3[8]={16,17,18,19,20,21,22,23},c4[8]={24,25,26,27,28,29,30,31},d8[8]={0,9,18,27,36,45,54,63},d7[7]={1,10,19,28,37,46,55},d6[6]={2,11,20,29,38,47},d5[5]={3,12,21,30,39},d4[4]={4,13,22,31};
 addp(0,10,a);addp(1,9,b);addp(2,8,c2);addp(3,8,c3);addp(4,8,c4);addp(5,8,d8);addp(6,7,d7);addp(7,6,d6);addp(8,5,d5);addp(9,4,d4);
 int n[10]={10,9,8,8,8,8,7,6,5,4};TOT=0;for(int i=0;i<10;i++){OFF[i]=TOT;TOT+=P3[n[i]];}OFF[10]=TOT;TOT+=64+64+2;}
static inline int phase(int e){int p=(60-e)/10;return p>5?5:p<0?0:p;}
static inline void feats(U P,U O,int*ix){i8 c[64];for(int i=0;i<64;i++)c[i]=(P>>i&1)+2*(O>>i&1);for(int j=0;j<np;j++){int v=0;for(int i=0;i<pn[j];i++)v=v*3+c[pat[j][i]];ix[j]=OFF[pk[j]]+v;}}
static long long nodes;
static int hand(U P,U O){U a=mob(P,O),b=mob(O,P);const U C=0x8100000000000081ULL,X=0x0042000000004200ULL;int e=64-POP(P|O);int v=(POP(a)-POP(b))*60+(POP(P&C)-POP(O&C))*900;U ec=~(P|O)&C;for(;ec;ec&=ec-1){int s=CTZ(ec);U x=s==0?0x200:s==7?0x4000:s==56?0x2000000000000ULL:0x40000000000000ULL;if(P&x)v-=450;if(O&x)v+=450;}if(e<14)v+=(POP(P)-POP(O))*20;return v;}
static int useW=0;
static inline int eval(U P,U O){if(!useW)return hand(P,O);int ix[NI];feats(P,O,ix);const i8*w=W[phase(64-POP(P|O))];int v=0;for(int j=0;j<np;j++)v+=w[ix[j]];v+=w[OFF[10]+POP(mob(P,O))]+w[OFF[10]+64+POP(mob(O,P))];return v*100/8;}
/* ---- 搜尋：分數＝最後相差幾顆 ×100 ---- */
typedef struct{u32 k;short s;i8 d,f,m;i8 pad[3];}TT; 
#define TS (1<<19)
static TT tt[TS]; static double stopAt; static int stopd;
static inline U hs(U P,U O){U h=P*0x9E3779B97F4A7C15ULL^(O*0xC2B2AE3D27D4EB4FULL+0x165667B19E3779F9ULL);h^=h>>29;h*=0xBF58476D1CE4E5B9ULL;return h^h>>32;}
static const i8 SQ[64]={9,1,6,6,6,6,1,9,1,0,3,3,3,3,0,1,6,3,5,4,4,5,3,6,6,3,4,4,4,4,3,6,6,3,4,4,4,4,3,6,6,3,5,4,4,5,3,6,1,0,3,3,3,3,0,1,9,1,6,6,6,6,1,9};
static int fin(U P,U O){int a=POP(P),b=POP(O),d=a-b;return(d>0?d+64-a-b:d<0?d-(64-a-b):0)*100;}
static int ab(U P,U O,int d,int a,int b,int ps){nodes++;if(!(nodes&2047)&&now()>stopAt){stopd=1;}if(stopd)return 0;U m=mob(P,O);if(!m){if(!mob(O,P))return fin(P,O);return -ab(O,P,d,-b,-a,1);}int e=64-POP(P|O);if(d<=0)return eval(P,O);
 if(e==1){int s=CTZ(m);U f=flip(s,P,O);return fin(P|f|m,O&~f);}
 U h=hs(P,O);TT*t=&tt[h&(TS-1)];u32 k=h>>32;int hm=-1;if(d>1&&t->k==k&&t->f){hm=t->m;if(t->d>=d){int s=t->s;if(t->f==1||(t->f==2&&s>=b)||(t->f==3&&s<=a))return s;}}
 int L[34],S[34],n=0;U x=m;while(x){int s=CTZ(x);x&=x-1;int v=SQ[s]*8;if(s==hm)v=1<<20;else if(d>2){U f=flip(s,P,O),NP=O&~f,NO=P|f|1ULL<<s;U mm=mob(NP,NO);v-=POP(mm)*24+POP(mm&0x8100000000000081ULL)*40;if(d>6&&useW)v-=eval(NP,NO)/8;}L[n]=s;S[n++]=v;}
 int best=-30000,bm=L[0],a0=a;for(int i=0;i<n;i++){int z=i;for(int j=i+1;j<n;j++)if(S[j]>S[z])z=j;int q=L[z];L[z]=L[i];L[i]=q;q=S[z];S[z]=S[i];S[i]=q;int s=L[i];U f=flip(s,P,O),NP=O&~f,NO=P|f|1ULL<<s;int v;if(!i)v=-ab(NP,NO,d-1,-b,-a,0);else{v=-ab(NP,NO,d-1,-a-1,-a,0);if(v>a&&v<b)v=-ab(NP,NO,d-1,-b,-a,0);}if(stopd)return 0;if(v>best){best=v;bm=s;if(v>a){a=v;if(a>=b)break;}}}
 if(d>1&&(t->k!=k||t->d<=d||1)){t->k=k;t->s=best;t->d=d;t->m=bm;t->f=best>=b?2:best>a0?1:3;}return best;}
/* 根節點：前 multi 手都算出準確分數 */
static struct{int m,s,d,n;int pv[16];}RS[34];static int RN,RD,REX;
static int pvline(U P,U O,int*o,int mx){int n=0;while(n<mx){U m=mob(P,O);if(!m){if(!mob(O,P))break;o[n++]=64;U z=P;P=O;O=z;continue;}U h=hs(P,O);TT*t=&tt[h&(TS-1)];if(t->k!=(u32)(h>>32)||!t->f||!(m>>t->m&1))break;int s=t->m;o[n++]=s;U f=flip(s,P,O),Q=O&~f;O=P|f|1ULL<<s;P=Q;}return n;}
static int root(U P,U O,double ms,int md,int multi){init();nodes=0;stopd=0;stopAt=now()+ms;U m=mob(P,O);RN=0;RD=0;REX=0;int n=0,L[34];while(m){L[n++]=CTZ(m);m&=m-1;}if(!n)return 0;int e=64-POP(P|O);if(multi>n)multi=n;static int sc[34];for(int i=0;i<n;i++)sc[i]=SQ[L[i]];
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(sc[j]>sc[i]){int t=sc[i];sc[i]=sc[j];sc[j]=t;t=L[i];L[i]=L[j];L[j]=t;}
 if(md<=0||md>e)md=e;for(int d=1;d<=md;d++){int dd=e-d<=2&&d<md?e:d;int C[34],CS[34],cn=0;for(int i=0;i<n;i++){int s=L[i];U f=flip(s,P,O),NP=O&~f,NO=P|f|1ULL<<s;int th=cn>=multi?CS[multi-1]:-30000;int v;if(th>-30000){v=-ab(NP,NO,dd-1,-th-1,-th,0);if(!stopd&&v>th)v=-ab(NP,NO,dd-1,-30000,30000,0);}else v=-ab(NP,NO,dd-1,-30000,30000,0);if(stopd)break;int p=cn;while(p>0&&CS[p-1]<v){C[p]=C[p-1];CS[p]=CS[p-1];p--;}C[p]=s;CS[p]=v;cn++;}
  if(stopd){if(RN||!cn)break;}int had=cn;for(int i=0;i<cn;i++)L[i]=C[i];if(cn<n&&stopd){} RN=had<multi?had:multi;RD=dd;REX=dd>=e;for(int i=0;i<RN;i++){RS[i].m=C[i];RS[i].s=CS[i];RS[i].d=dd;U f=flip(C[i],P,O);RS[i].pv[0]=C[i];RS[i].n=1+pvline(O&~f,P|f|1ULL<<C[i],RS[i].pv+1,12);}if(stopd)break;d=dd;}
 if(!RN){RS[0].m=L[0];RS[0].s=0;RS[0].n=1;RS[0].pv[0]=L[0];RN=1;}return RN;}
#ifndef NATIVE
static int out[4+8*20];static unsigned io[4];EX int*outp(void){return out;}EX unsigned*iop(void){return io;}EX i8*wp(void){init();useW=1;return (i8*)W;}EX int wrow(void){init();return sizeof W[0];}EX int wtot(void){init();return TOT;}
EX int think(double ms,int depth,int multi){U P=io[0]|(U)io[1]<<32,O=io[2]|(U)io[3]<<32;int n=root(P,O,ms,depth,multi>8?8:multi);out[0]=n;out[1]=RD;out[2]=REX;out[3]=(int)(nodes/1000);for(int i=0;i<n;i++){int*o=out+4+i*20;o[0]=RS[i].m;o[1]=RS[i].s;o[2]=RS[i].n;for(int j=0;j<RS[i].n;j++)o[3+j]=RS[i].pv[j];}return n;}
#else
static u32 sd=1;static u32 rn(void){sd^=sd<<13;sd^=sd>>17;sd^=sd<<5;return sd;}
static int load(const char*f){FILE*h=fopen(f,"rb");if(!h)return 0;init();for(int p=0;p<NPH;p++)if(fread(W[p],1,TOT,h)!=TOT)return 0;fclose(h);return 1;}
typedef struct{U P,O;short v;}Rec;
int main(int c,char**v){init();if(c>1&&!strcmp(v[1],"gen")){/* gen seed games depth out [weights] */sd=atoi(v[2])*7919+13;int G=atoi(v[3]),D=atoi(v[4]);FILE*h=fopen(v[5],"wb");if(c>6)useW=load(v[6]);stopAt=1e18;for(int g=0;g<G;g++){U P=0x0000000810000000ULL,O=0x0000001008000000ULL;Rec R[70];int n=0,sg[70],side=1,rp=8+rn()%14,val=0,done=0;while(1){U m=mob(P,O);if(!m){if(!mob(O,P)){val=side*fin(P,O);break;}U t=P;P=O;O=t;side=-side;continue;}int e=64-POP(P|O);if(n>=rp||e<56){R[n].P=P;R[n].O=O;sg[n]=side;}else{R[n].P=0;sg[n]=side;}n++;if(e<=12){val=side*ab(P,O,60,-6500,6500,0);/* 剩下的局面也記下來 */for(int q=0;q<9;q++){m=mob(P,O);if(!m){if(!mob(O,P))break;U t=P;P=O;O=t;side=-side;continue;}int L[34],k=0;while(m){L[k++]=CTZ(m);m&=m-1;}int s=L[rn()%k];U f=flip(s,P,O),Q=O&~f;O=P|f|1ULL<<s;P=Q;side=-side;if(!mob(P,O)&&!mob(O,P))break;Rec x;x.P=P;x.O=O;x.v=ab(P,O,60,-6500,6500,0)/100;fwrite(&x,sizeof x,1,h);}break;}
   int L[34],k=0,s;while(m){L[k++]=CTZ(m);m&=m-1;}if(n<=rp||rn()%100<4)s=L[rn()%k];else{int b=-40000;s=L[0];for(int i=0;i<k;i++){U f=flip(L[i],P,O);int x=-ab(O&~f,P|f|1ULL<<L[i],D-1,-30000,30000,0)+(int)(rn()%120);if(x>b){b=x;s=L[i];}}}U f=flip(s,P,O),Q=O&~f;O=P|f|1ULL<<s;P=Q;side=-side;}
  for(int i=0;i<n;i++)if(R[i].P){R[i].v=val*sg[i]/100;fwrite(&R[i],sizeof(Rec),1,h);}}fclose(h);return 0;}
 if(c>1&&!strcmp(v[1],"train")){/* train out epochs files… */static float w[NPH][350000];static Rec*A;long N=0,cap=0;for(int i=4;i<c;i++){FILE*h=fopen(v[i],"rb");fseek(h,0,SEEK_END);long z=ftell(h)/sizeof(Rec);rewind(h);A=realloc(A,(N+z)*sizeof(Rec));N+=fread(A+N,sizeof(Rec),z,h);fclose(h);}printf("局面 %ld\n",N);for(long i=N-1;i>0;i--){long j=((U)rn()<<16^rn())%(i+1);Rec t=A[i];A[i]=A[j];A[j]=t;}long T=N/20;int E=atoi(v[3]);for(int e=0;e<E;e++){float lr=.0035f*(1-.85f*e/E);double se=0;for(long i=T;i<N;i++){U P=A[i].P,O=A[i].O;int ix[NI];feats(P,O,ix);int ph=phase(64-POP(P|O));float*q=w[ph],y=A[i].v,s=0;int a=OFF[10]+POP(mob(P,O)),b=OFF[10]+64+POP(mob(O,P));for(int j=0;j<np;j++)s+=q[ix[j]];s+=q[a]+q[b];float r=(y-s);se+=r*r;r*=lr;for(int j=0;j<np;j++)q[ix[j]]+=r;q[a]+=r;q[b]+=r;/* 相鄰階段帶一點 */if(ph<5&&rn()%6==0){}}double te=0;for(long i=0;i<T;i++){U P=A[i].P,O=A[i].O;int ix[NI];feats(P,O,ix);float*q=w[phase(64-POP(P|O))],s=0;for(int j=0;j<np;j++)s+=q[ix[j]];s+=q[OFF[10]+POP(mob(P,O))]+q[OFF[10]+64+POP(mob(O,P))];te+=(A[i].v-s)*(A[i].v-s);}printf("第 %d 輪 訓練 %.2f 驗證 %.2f\n",e,sqrt(se/(N-T)),sqrt(te/T));fflush(stdout);}FILE*h=fopen(v[2],"wb");for(int p=0;p<NPH;p++)for(int i=0;i<TOT;i++){float x=w[p][i]*8;i8 z=x>127?127:x<-127?-127:(i8)lrintf(x);fwrite(&z,1,1,h);}fclose(h);return 0;}
 if(c>1&&!strcmp(v[1],"match")){/* match wA wB games ms：- 表示手寫評估 */static i8 A[NPH][350000],B[NPH][350000];int ua=load(v[2]);memcpy(A,W,sizeof W);int ub=load(v[3]);memcpy(B,W,sizeof W);int w=0,l=0,dr=0,G=atoi(v[4]);double ms=atof(v[5]),tot=0;sd=77;for(int g=0;g<G;g++){static int op[12];if(!(g&1))for(int i=0;i<12;i++)op[i]=rn();U P=0x0000000810000000ULL,O=0x0000001008000000ULL;int side=1,n=0;while(1){U m=mob(P,O);if(!m){if(!mob(O,P)){int x=side*fin(P,O);if(g&1)x=-x;tot+=x/100.;if(x>0)w++;else if(x<0)l++;else dr++;break;}U t=P;P=O;O=t;side=-side;continue;}int s;if(n<8){int k=op[n]%POP(m);k=k<0?-k:k;while(k--)m&=m-1;s=CTZ(m);}else{int a=(side>0)^(g&1);useW=a?ua:ub;memcpy(W,a?A:B,sizeof W);memset(tt,0,sizeof tt);root(P,O,ms,0,1);s=RS[0].m;}n++;U f=flip(s,P,O),Q=O&~f;O=P|f|1ULL<<s;P=Q;side=-side;}}printf("A 勝 %d 負 %d 和 %d 平均 %+.1f 顆\n",w,l,dr,tot/G);return 0;}
 if(c>1&&!strcmp(v[1],"perft")){U P=0x0000000810000000ULL,O=0x0000001008000000ULL;long pf(U P,U O,int d,int ps){if(!d)return 1;U m=mob(P,O);if(!m){if(ps)return 1;return pf(O,P,d-1,1);}long n=0;while(m){int s=CTZ(m);m&=m-1;U f=flip(s,P,O);n+=pf(O&~f,P|f|1ULL<<s,d-1,0);}return n;}for(int d=1;d<10;d++)printf("%d %ld\n",d,pf(P,O,d,0));return 0;}
 if(c>1&&!strcmp(v[1],"bench")){useW=c>2&&load(v[2]);U P=0x0000000810000000ULL,O=0x0000001008000000ULL;sd=5;for(int i=0;i<34;i++){U m=mob(P,O);if(!m){U t=P;P=O;O=t;continue;}int k=rn()%POP(m);while(k--)m&=m-1;int s=CTZ(m);U f=flip(s,P,O),Q=O&~f;O=P|f|1ULL<<s;P=Q;if(i==12||i==33){double t=now();root(P,O,3000,0,3);printf("空 %d 深 %d 底 %d 節點 %lldk %.0fms 分 %d\n",64-POP(P|O),RD,REX,nodes/1000,now()-t,RS[0].s);}}return 0;}
 return 0;}
#endif
