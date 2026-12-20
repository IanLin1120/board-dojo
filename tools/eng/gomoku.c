/* 五子棋引擎：棋型表逐格更新、PVS＋置換表、葉節點連續衝四（VCF）、根節點連續進攻（VCT）、禁手 */
typedef unsigned long long U; typedef unsigned int u32; typedef unsigned char u8; typedef signed char i8;
#ifdef NATIVE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e3+t.tv_nsec/1e6;}
#define EX
#else
__attribute__((import_module("env"),import_name("now"))) double now(void);
#define EX __attribute__((visibility("default")))
void*memset(void*d,int c,__SIZE_TYPE__ n){char*p=d;while(n--)*p++=c;return d;}
void*memcpy(void*d,const void*s,__SIZE_TYPE__ n){char*p=d;const char*q=s;while(n--)*p++=*q++;return d;}
#endif
#define MX 361
#define MT 30000
static int n,N,rT3,rT4,rOL,rBL;                    /* 規則：三三、四四（0 可以、1 先手禁、2 雙方禁）、長連、兩頭堵 */
static u8 b[MX],K[3][MX][4],MXC[3][MX],near_[MX];static short NB[MX][4][8];static int S[3][MX],tot[3];
static u8 T[2][6561];static const int V[8]={0,1,10,14,78,96,640,3200};static int P3[8]={1,3,9,27,81,243,729,2187};static int tini;
static U Z[3][MX],key;static const i8 DX[4]={1,0,1,1},DY[4]={0,1,1,-1};
static int at(int x,int y){return x<0||y<0||x>=n||y>=n?3:b[y*n+x];}
/* ---- 九格窗口的棋型：1 單子 2 活二 3 眠三 4 活三 5 衝四 6 活四 7 成五 ---- */
static int wrun(const u8*w,int i){int a=i,c=i;while(a>0&&w[a-1]==1)a--;while(c<8&&w[c+1]==1)c++;return c-a+1;}
static int w5(const u8*w,int i,int ex){int r=wrun(w,i);return ex?r==5:r>=5;}
static int p5(u8*w,int ex){int k=0;for(int i=0;i<9;i++)if(!w[i]){w[i]=1;if(w5(w,i,ex))k++;w[i]=0;}return k;}
static int cls(u8*w,int ex){if(w5(w,4,ex))return 7;int k=p5(w,ex);if(k)return k>1&&wrun(w,4)<=4?6:k>1?6:5;int s3=0;for(int i=1;i<8;i++)if(!w[i]){w[i]=1;int q=p5(w,ex),r=wrun(w,i);w[i]=0;if(q>1&&r==4)return 4;if(q)s3=1;}if(s3)return 3;for(int i=1;i<8;i++)if(!w[i]){w[i]=1;int y=0;for(int j=1;j<8&&!y;j++)if(!w[j]){w[j]=1;if(p5(w,ex)>1&&wrun(w,j)==4)y=1;w[j]=0;}w[i]=0;if(y)return 2;}return 1;}
static U rs=88172645463325252ULL;static U rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static void tinit(void){if(tini)return;tini=1;for(int ex=0;ex<2;ex++)for(int k=0;k<6561;k++){u8 w[9];int q=k;for(int i=0;i<9;i++){if(i==4){w[4]=1;continue;}w[i]=q%3;q/=3;}T[ex][k]=cls(w,ex);}for(int c=1;c<3;c++)for(int i=0;i<MX;i++)Z[c][i]=rnd();}
static inline int xof(int c){return c==1?(rOL?1:0):(rOL==1?1:0);}
static inline void re(int i,int d,int c){const short*a=NB[i][d];int k=0;for(int j=0;j<8;j++){int q=a[j];k+=q<0?2*P3[j]:b[q]?(b[q]==c?P3[j]:2*P3[j]):0;}int q=T[xof(c)][k],o=K[c][i][d];if(q==o)return;K[c][i][d]=q;int dv=V[q]-V[o];S[c][i]+=dv;if(!b[i])tot[c]+=dv;u8*z=K[c][i];int m=z[0];if(z[1]>m)m=z[1];if(z[2]>m)m=z[2];if(z[3]>m)m=z[3];MXC[c][i]=m;}
static void bump(int i,int v){int x=i%n,y=i/n;for(int dy=-2;dy<3;dy++)for(int dx=-2;dx<3;dx++){int X=x+dx,Y=y+dy;if(X>=0&&Y>=0&&X<n&&Y<n)near_[Y*n+X]+=v;}}
static void put(int i,int c){if(c){tot[1]-=S[1][i];tot[2]-=S[2][i];b[i]=c;key^=Z[c][i];bump(i,1);}else{key^=Z[b[i]][i];b[i]=0;tot[1]+=S[1][i];tot[2]+=S[2][i];bump(i,-1);}for(int d=0;d<4;d++){const short*a=NB[i][d];for(int j=0;j<8;j++)if(a[j]>=0){re(a[j],d,1);re(a[j],d,2);}}}
static void setup(const u8*bd){tinit();N=n*n;key=0;for(int i=0;i<N;i++){b[i]=bd[i];near_[i]=0;if(b[i])key^=Z[b[i]][i];int x=i%n,y=i/n;for(int d=0;d<4;d++){int j=0;for(int k=-4;k<5;k++){if(!k)continue;int X=x+DX[d]*k,Y=y+DY[d]*k;NB[i][d][j++]=X<0||Y<0||X>=n||Y>=n?-1:Y*n+X;}}}for(int c=1;c<3;c++){tot[c]=0;for(int i=0;i<N;i++){S[c][i]=0;MXC[c][i]=0;for(int d=0;d<4;d++)K[c][i][d]=0;}for(int i=0;i<N;i++)for(int d=0;d<4;d++)re(i,d,c);}for(int i=0;i<N;i++)if(b[i])bump(i,1);}
/* 一格的威力：70 成五、60 活四或雙四、55 四三、45 雙活三、40 衝四、32 活三… */
static inline int powr(int i,int c){const u8*q=K[c][i];int m=0,f=0,t=0;for(int d=0;d<4;d++){int k=q[d];if(k>m)m=k;f+=k==5||k==6;t+=k==4;}return m==7?70:m==6||f>1?60:f&&t?55:t>1?45:m*8;}
/* ---- 完整規則判斷（禁手、長連、兩頭堵） ---- */
static int runl(int i,int c,int d,int*e0,int*e1,int has){int x=i%n,y=i/n,a=1,z=1;while(at(x+DX[d]*a,y+DY[d]*a)==c)a++;while(at(x-DX[d]*z,y-DY[d]*z)==c)z++;*e0=at(x+DX[d]*a,y+DY[d]*a);*e1=at(x-DX[d]*z,y-DY[d]*z);return a+z-1;}
static int ok5(int c,int L,int e0,int e1){return L==5?!(rBL&&e0&&e1):L>5&&(rOL==0||rOL==2&&c==2);}
static int five(int i,int c){for(int d=0;d<4;d++){int p,q,L=runl(i,c,d,&p,&q,0);if(ok5(c,L,p,q))return 1;}return 0;}
static int inrun(int i,int e,int c,int d){/* e 放子後的連線包含 i 嗎 */int x=e%n,y=e/n,a=1,z=1;while(at(x+DX[d]*a,y+DY[d]*a)==c){if((y+DY[d]*a)*n+x+DX[d]*a==i)return 1;a++;}while(at(x-DX[d]*z,y-DY[d]*z)==c){if((y-DY[d]*z)*n+x-DX[d]*z==i)return 1;z++;}return 0;}
static int pts(int i,int c,int d){int x=i%n,y=i/n,k2=0;for(int k=-4;k<5;k++){int X=x+DX[d]*k,Y=y+DY[d]*k;if(!k||at(X,Y))continue;int e=Y*n+X,p,q,L=runl(e,c,d,&p,&q,0);if(ok5(c,L,p,q)&&inrun(i,e,c,d))k2++;}return k2;}
static int foul(int i,int c,int dep);
static int open3(int i,int c,int d,int dep){int x=i%n,y=i/n;for(int k=-3;k<4;k++){int X=x+DX[d]*k,Y=y+DY[d]*k;if(!k||at(X,Y))continue;int e=Y*n+X,p,q;b[e]=c;int r=inrun(i,e,c,d)&&runl(e,c,d,&p,&q,0)==4&&pts(e,c,d)>1;b[e]=0;if(r&&!(dep<3&&foul(e,c,dep+1)))return 1;}return 0;}
static inline int banq(int t,int c){return t==2||(t==1&&c==1);}
static int foul(int i,int c,int dep){int b3=banq(rT3,c),b4=banq(rT4,c),b6=rOL==2&&c==1;if(!b3&&!b4&&!b6)return 0;if(five(i,c))return 0;int w=b[i];b[i]=c;int n3=0,n4=0,r=0,p,q;for(int d=0;d<4;d++){int L=runl(i,c,d,&p,&q,0);if(b6&&L>5){r=1;break;}int k=pts(i,c,d);if(k)n4+=k>1&&L!=4?2:1;else if(b3&&open3(i,c,d,dep))n3++;}b[i]=w;return r||(b4&&n4>1)||(b3&&n3>1);}
static inline int hasban(int c){return banq(rT3,c)||banq(rT4,c)||(rOL==2&&c==1);}
static inline int legal(int i,int c){return !hasban(c)||(powr(i,c)<45&&rOL!=2)||!foul(i,c,0);}
static inline int win(int i,int c){return MXC[c][i]==7&&((!rBL&&rOL!=2)||five(i,c));}
static int wins(int c,int*o){int k=0;for(int i=0;i<N;i++)if(MXC[c][i]==7&&!b[i]&&win(i,c)){o[k++]=i;if(k>3)break;}return k;}
/* ---- 連續衝四 ---- */
static int vn,vlim;static int vline[40];
static int vcf(int c,int dep){int o=3-c,w[4],f[4];if(++vn>vlim||dep>17)return 0;if(wins(c,w)){vline[dep*2]=w[0];return dep*2+1;}int nf=wins(o,f);if(nf>1)return 0;int L[64],P[64],k=0;if(nf){if(powr(f[0],c)>=40&&powr(f[0],c)!=45&&legal(f[0],c)){L[0]=f[0];P[0]=1;k=1;}}else for(int i=0;i<N&&k<60;i++)if(!b[i]&&MXC[c][i]>4){int p=powr(i,c);if(p>=40&&legal(i,c)){int j=k++;while(j>0&&P[j-1]<p*1000+S[c][i]){P[j]=P[j-1];L[j]=L[j-1];j--;}P[j]=p*1000+S[c][i];L[j]=i;}}
 for(int z=0;z<k;z++){int i=L[z],g[4],h[4];put(i,c);int m=wins(c,g),r=0,ob=wins(o,h);vline[dep*2]=i;if(!ob&&m>1){vline[dep*2+1]=g[0];vline[dep*2+2]=g[1];r=dep*2+3;}else if(!ob&&m==1){if(!legal(g[0],o)){vline[dep*2+1]=g[0];r=dep*2+2;}else{put(g[0],o);r=vcf(c,dep+1);put(g[0],0);if(r){vline[dep*2]=i;vline[dep*2+1]=g[0];}}}put(i,0);if(r)return r;if(vn>vlim)return 0;}return 0;}
/* ---- 搜尋 ---- */
typedef struct{u32 k;short s,m;i8 d,f;short e;}TT;
#define TS (1<<18)
static TT tt[TS];static long long nodes;static double stopAt;static int stopd,kil[128][2],hist[3][MX];
static int evalf(int c){int o=3-c;double a=tot[c],z=tot[o];int v=(int)(a*1.28-z);return v>9000?9000:v<-9000?-9000:v;}
static int novcf;
static int ab(int d,int al,int be,int c,int ply){nodes++;if(!(nodes&1023)&&now()>stopAt)stopd=1;if(stopd)return 0;if(ply>100)return evalf(c);int o=3-c,w[4],f[4];if(wins(c,w))return MT-ply;int nf=wins(o,f);if(nf>1)return -MT+ply+1;if(nf){if(!legal(f[0],c))return -MT+ply+1;put(f[0],c);int v=-ab(d>0&&ply>30?d-1:d,-be,-al,o,ply+1);put(f[0],0);return v;}
 if(MT-ply-2<=al)return al;
 U h=key^(c==1?0:0x9E3779B97F4A7C15ULL);TT*t=&tt[h&(TS-1)];u32 hk=h>>32;int hm=-1;if(t->k==hk&&t->f){hm=t->m;if(t->d>=d){int s=t->s;if(s>29000)s-=ply;else if(s<-29000)s+=ply;if(t->f==1||(t->f==2&&s>=be)||(t->f==3&&s<=al))return s;}}
 int my=0,op=0,m4=0;for(int i=0;i<N;i++)if(!b[i]){if(MXC[c][i]>4){int p=powr(i,c);if(p==60){if(!rBL&&legal(i,c))return MT-ply-2;}if(p>my)my=p;m4=1;}if(MXC[o][i]>3){int p=powr(i,o);if(p>=55&&p>op&&legal(i,o))op=p;}}
 /* 有衝四可用：先看能不能一路衝到贏 */if(m4&&!novcf){vn=0;vlim=d>2?400:d>0?160:70;int r=vcf(c,0);if(r)return MT-ply-r+1;}
 if(d<=0){int v=evalf(c);if(op>=60)v-=700;else if(op==55)v-=250;return v;}
 int L[MX],P[MX],k=0,lim=d>5?16:d>3?13:d>1?11:9;for(int i=0;i<N;i++)if(!b[i]&&near_[i]){int p=powr(i,c),q=powr(i,o),s;if(op>=60){/* 對方下一手會做出活四：只考慮擋、或自己衝四 */int y=p>=40&&p!=45;if(!y)for(int z=0;z<4;z++)if(K[o][i][z]>4)y=1;if(!y)continue;}s=p*p*6+q*q*5+S[c][i]*5+S[o][i]*4+hist[c][i]/8;if(i==hm)s=1<<29;else if(i==kil[ply][0])s+=4000;else if(i==kil[ply][1])s+=2500;int j=k<lim?k++:P[lim-1]<s?lim-1:-1;if(j<0)continue;while(j>0&&P[j-1]<s){P[j]=P[j-1];L[j]=L[j-1];j--;}P[j]=s;L[j]=i;}
 if(!k)return op>=60?-MT+ply+4:evalf(c);int best=-MT*2,bm=L[0],a0=al,cnt=0;for(int z=0;z<k;z++){int i=L[z];if(!legal(i,c))continue;int p=powr(i,c),q=powr(i,o);put(i,c);int v;if(!cnt)v=-ab(d-1,-be,-al,o,ply+1);else{int rd=d>2&&z>3&&p<32&&q<45&&op<55?1+(z>8):0;v=-ab(d-1-rd,-al-1,-al,o,ply+1);if(rd&&v>al)v=-ab(d-1,-al-1,-al,o,ply+1);if(v>al&&v<be)v=-ab(d-1,-be,-al,o,ply+1);}put(i,0);if(stopd)return 0;cnt++;if(v>best){best=v;bm=i;if(v>al){al=v;if(v>=be){if(kil[ply][0]!=i){kil[ply][1]=kil[ply][0];kil[ply][0]=i;}hist[c][i]+=d*d;if(hist[c][i]>20000)for(int x=0;x<N;x++)hist[c][x]>>=1;break;}}}}
 if(!cnt)return -MT+ply+2;int s=best;if(s>29000)s+=ply;else if(s<-29000)s-=ply;if(t->k!=hk||t->d<=d||!t->f){t->k=hk;t->s=s;t->m=bm;t->d=d;t->f=best>=be?2:best>a0?1:3;}return best;}
/* ---- 連續進攻（衝四＋活三）：證明必勝；回傳總手數 ---- */
static int tn_,tlim,tline[64];
static int vct(int c,int dep,int dl){int o=3-c,w[4],f[4];if(++tn_>tlim||(!(tn_&255)&&now()>stopAt)){tn_=tlim+1;return 0;}if(wins(c,w)){tline[dep]=w[0];return dep+1;}int nf=wins(o,f);if(nf>1)return 0;vn=0;vlim=300;int r=vcf(c,0);if(r){for(int i=0;i<r&&dep+i<60;i++)tline[dep+i]=vline[i];return dep+r;}if(dl<=0)return 0;int L[32],P[32],k=0;for(int i=0;i<N;i++){if(b[i]||(nf&&i!=f[0])||MXC[c][i]<4)continue;int p=powr(i,c);if(p<32||!legal(i,c))continue;int s=p*200+S[c][i]*2+S[o][i],j=k<14?k++:P[13]<s?13:-1;if(j<0)continue;while(j>0&&P[j-1]<s){P[j]=P[j-1];L[j]=L[j-1];j--;}P[j]=s;L[j]=i;}
 for(int z=0;z<k;z++){int i=L[z],g[4],h[4];put(i,c);int m=wins(c,g),ob=wins(o,h),res=0,D[64],dk=0;if(m>1&&!ob){tline[dep]=i;tline[dep+1]=g[0];tline[dep+2]=g[1];put(i,0);return dep+3;}if(ob&&!m){put(i,0);continue;}if(m){if(ob){put(i,0);continue;}D[dk++]=g[0];}else{int op=0;for(int e=0;e<N;e++)if(!b[e]){if(MXC[c][e]>5||powr(e,c)>=60)op=1;}if(!op){put(i,0);continue;}for(int e=0;e<N&&dk<60;e++)if(!b[e]){int y=MXC[o][e]>4;for(int q=0;q<4&&!y;q++)if(K[c][e][q]>4)y=1;if(y)D[dk++]=e;}}
  int ok=1,lg=0,sv[64];for(int q=0;q<dk&&ok;q++){if(!legal(D[q],o))continue;put(D[q],o);int x=vct(c,dep+2,dl-1);put(D[q],0);if(!x)ok=0;else if(x>lg){lg=x;sv[0]=D[q];for(int y=dep+2;y<x&&y<60;y++)sv[y-dep]=tline[y];}}put(i,0);if(ok){if(!lg){tline[dep]=i;return dep+1;}tline[dep]=i;tline[dep+1]=sv[0];for(int y=dep+2;y<lg&&y<60;y++)tline[y]=sv[y-dep];return lg;}if(tn_>tlim)return 0;}return 0;}
static struct{int m,s,k,v;int pv[20];}RS[MX];static int RN,RD;
static int pvl(int c,int*o,int mx){int k=0,st[24];while(k<mx){int w[4];int m=-1;if(wins(c,w)){o[k]=w[0];return k+1>mx?mx:(k++,({for(int q=k-2;q>=0;q--)put(o[q],0);0;}),k);}if(wins(3-c,w))m=w[0];else{U h=key^(c==1?0:0x9E3779B97F4A7C15ULL);TT*t=&tt[h&(TS-1)];if(t->k==(u32)(h>>32)&&t->f&&t->f!=3)m=t->m;}if(m<0||m>=N||b[m]||!legal(m,c))break;o[k++]=m;put(m,c);c=3-c;}for(int q=k-1;q>=0;q--)put(o[q],0);return k;}
static int root(int c,double ms,int md,int multi,int vf){double t0=now();nodes=0;stopd=0;stopAt=t0+ms;RN=RD=0;if(md<=0)md=40;for(int i=0;i<128;i++)kil[i][0]=kil[i][1]=-1;for(int i=0;i<N;i++)hist[1][i]=hist[2][i]=0;int any=0;for(int i=0;i<N;i++)any|=b[i];int mid=(n/2)*n+n/2;if(!any){RS[0].m=mid;RS[0].s=0;RS[0].k=1;RS[0].pv[0]=mid;RS[0].v=0;RD=1;return RN=1;}
 int o=3-c,L[MX],P[MX],k=0,w[4],f[4],nw=wins(c,w),nf=wins(o,f);for(int i=0;i<N;i++)if(!b[i]&&(near_[i]||(nf&&i==f[0]))&&legal(i,c)){int p=powr(i,c),q=powr(i,o),s=p*p*6+q*q*5+S[c][i]*5+S[o][i]*4;if(win(i,c))s=1<<29;else if(nf&&i==f[0])s=1<<28;int j=k++;while(j>0&&P[j-1]<s){P[j]=P[j-1];L[j]=L[j-1];j--;}P[j]=s;L[j]=i;}if(!k){for(int i=0;i<N;i++)if(!b[i]&&legal(i,c)){L[k++]=i;break;}if(!k)return 0;}if(k>22)k=22;if(multi>k)multi=k;
 int wl=0,wm[64],wt=0;if(!nw&&vf){vn=0;vlim=60000;wl=vcf(c,0);if(wl){wt=1;for(int i=0;i<wl;i++)wm[i]=vline[i];}else if(vf>1&&!nf){double sv=stopAt;stopAt=t0+ms*.28;for(int dl=2;dl<7&&!wl;dl++){tn_=0;tlim=60000;wl=vct(c,0,dl);if(now()>stopAt)break;}stopAt=sv;if(wl){wt=2;for(int i=0;i<wl&&i<60;i++)wm[i]=tline[i];}}}
 if(wl&&multi==1){RS[0].m=wm[0];RS[0].s=MT-wl;RS[0].v=wt;RS[0].k=wl>18?18:wl;for(int i=0;i<RS[0].k;i++)RS[0].pv[i]=wm[i];RD=wl;return RN=1;}
 for(int d=1;d<=md;d++){int C[MX],CS[MX],cn=0;for(int z=0;z<k;z++){int i=L[z],v,th=cn>=multi?CS[multi-1]:-MT*2;if(win(i,c))v=MT-1;else if(wl&&i==wm[0])v=MT-wl;else{put(i,c);if(th>-MT*2){v=-ab(d-1,-th-1,-th,o,1);if(!stopd&&v>th)v=-ab(d-1,-MT*2,-th,o,1);}else v=-ab(d-1,-MT*2,MT*2,o,1);put(i,0);}if(stopd)break;int p=cn;while(p>0&&CS[p-1]<v){C[p]=C[p-1];CS[p]=CS[p-1];p--;}C[p]=i;CS[p]=v;cn++;}
  if(stopd&&(RN||!cn))break;if(cn==k)for(int z=0;z<k;z++)L[z]=C[z];RN=cn<multi?cn:multi;RD=d;for(int z=0;z<RN;z++){RS[z].m=C[z];RS[z].s=CS[z];RS[z].v=0;RS[z].pv[0]=C[z];if(wl&&C[z]==wm[0]){RS[z].v=wt;RS[z].k=wl>18?18:wl;for(int i=0;i<RS[z].k;i++)RS[z].pv[i]=wm[i];}else{put(C[z],c);RS[z].k=CS[z]==MT-1?1:1+pvl(o,RS[z].pv+1,14);put(C[z],0);}}if(stopd)break;if(k==1&&d>1)break;if(CS[0]<-29000&&MT+CS[0]<=d)break;if(CS[0]>29000&&(multi==1||MT-CS[0]<=d))break;}
 if(!RN){RS[0].m=L[0];RS[0].s=0;RS[0].k=1;RS[0].pv[0]=L[0];RN=1;}return RN;}
#ifndef NATIVE
static u8 io[8+MX];static int out[4+24*MX];EX u8*iop(void){return io;}EX int*outp(void){return out;}
/* io：路數、三三、四四、長連、兩頭堵、輪到誰、連攻等級；後面是棋盤 */
EX int think(double ms,int md,int multi){if(n!=io[0]||rT3!=io[1]||rT4!=io[2]||rOL!=io[3]||rBL!=io[4])memset(tt,0,sizeof tt);n=io[0];rT3=io[1];rT4=io[2];rOL=io[3];rBL=io[4];novcf=io[7];setup(io+8);int k=root(io[5],ms,md,multi,io[6]);out[0]=k;out[1]=RD;out[3]=nodes/1000;for(int i=0;i<k;i++){int*o=out+4+i*24;o[0]=RS[i].m;o[1]=RS[i].s;o[2]=RS[i].k;o[3]=RS[i].v;for(int j=0;j<RS[i].k;j++)o[4+j]=RS[i].pv[j];}return k;}
#endif
