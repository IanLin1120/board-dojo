/* 西洋跳棋引擎（八乘八、一定要吃、可連吃）：位元棋盤、PVS＋置換表、吃子延伸 */
typedef unsigned long long U; typedef unsigned int u32; typedef signed char i8;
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
#define POP __builtin_popcountll
#define CTZ __builtin_ctzll
/* 格子 r*8+f，r=0 在最上面；先手（黑）在下面，往上走 */
typedef struct{U m[2],k[2];int s;}B; typedef struct{i8 f,t,n,pr;i8 p[12];U c;}M;
#define NA 0x7f7f7f7f7f7f7f7fULL
#define NH 0xfefefefefefefefeULL
static inline int step(int s,int d){int r=s>>3,f=s&7;r+=d&2?1:-1;f+=d&1?1:-1;return r<0||f<0||r>7||f>7?-1:r*8+f;}
static i8 ST[64][4];static int ini;static void init(void){if(ini)return;ini=1;for(int s=0;s<64;s++)for(int d=0;d<4;d++)ST[s][d]=step(s,d);}
/* 兵可以走的方向：先手 0,1（往上）、後手 2,3 */
static int jumps(U occ,U op,int s,int side,int king,M*base,M*L,int n,int dep){int any=0;for(int d=0;d<4;d++){if(!king&&(side?d<2:d>1))continue;int a=ST[s][d];if(a<0||!(op>>a&1)||base->c>>a&1)continue;int t=ST[a][d];if(t<0||occ>>t&1)continue;any=1;M x=*base;x.c|=1ULL<<a;if(x.n<12)x.p[x.n++]=t;x.t=t;int cr=!king&&(side?t>55:t<8);if(cr)x.pr=1;/* 走到底線升王，這一步就結束 */int n2=cr||n>60?n:jumps(occ,op,t,side,king,&x,L,n,dep+1);if(n2==n&&n<63)L[n++]=x;else n=n2;}return n;(void)any;}
static int gen(const B*b,M*L){int s=b->s,n=0;U me=b->m[s]|b->k[s],op=b->m[!s]|b->k[!s],occ=me|op;
 for(U x=me;x;x&=x-1){int f=CTZ(x),kg=b->k[s]>>f&1;M q;q.f=f;q.t=f;q.n=0;q.pr=0;q.c=0;n=jumps(occ&~(1ULL<<f),op,f,s,kg,&q,L,n,0);}if(n)return n;
 for(U x=me;x;x&=x-1){int f=CTZ(x),kg=b->k[s]>>f&1;for(int d=0;d<4;d++){if(!kg&&(s?d<2:d>1))continue;int t=ST[f][d];if(t<0||occ>>t&1)continue;M*q=&L[n++];q->f=f;q->t=t;q->n=1;q->p[0]=t;q->c=0;q->pr=!kg&&(s?t>55:t<8);}}return n;}
static inline B mk(const B*b,const M*m){B r=*b;int s=b->s;U f=1ULL<<m->f,t=1ULL<<m->t;if(r.k[s]&f){r.k[s]^=f;r.k[s]|=t;}else{r.m[s]^=f;if(m->pr)r.k[s]|=t;else r.m[s]|=t;}r.m[!s]&=~m->c;r.k[!s]&=~m->c;r.s=!s;return r;}
static const i8 CEN[64]={0,2,0,2,0,2,0,0, 2,0,4,0,4,0,3,0, 0,4,0,7,0,6,0,2, 2,0,7,0,8,0,4,0, 0,4,0,8,0,7,0,2, 2,0,6,0,7,0,4,0, 0,3,0,4,0,4,0,2, 0,0,2,0,2,0,2,0};
static int eval(const B*b){int v=0,n0=POP(b->m[0]),n1=POP(b->m[1]),k0=POP(b->k[0]),k1=POP(b->k[1]),tot=n0+n1+k0+k1;v=(n0-n1)*100+(k0-k1)*(tot<9?150:138);
 for(int s=0;s<2;s++){int w=0;U occ=b->m[0]|b->m[1]|b->k[0]|b->k[1],me=b->m[s]|b->k[s];for(U x=b->m[s];x;x&=x-1){int q=CTZ(x),r=s?q>>3:7-(q>>3),f=q&7;w+=r*(tot<12?5:2)+CEN[q];if(r==6)w+=8;if(f==0||f==7)w-=2;/* 後面有人撐著 */for(int d=s?0:2,e=d+2;d<e;d++){int z=ST[q][d];if(z<0||me>>z&1)w+=2;}
   if(tot<14){/* 前面沒有敵人擋：快升王 */int open=1;for(U y=b->m[!s]|b->k[!s];y;y&=y-1){int z=CTZ(y),rz=s?z>>3:7-(z>>3);int df=(z&7)-f;if(rz>r&&(df<0?-df:df)<=rz-r){open=0;break;}}if(open)w+=r*7;}}
  for(U x=b->k[s];x;x&=x-1){int q=CTZ(x),m=0;w+=CEN[q]*3;for(int d=0;d<4;d++){int z=ST[q][d];if(z>=0&&!(occ>>z&1))m++;}w+=m*3-(m==0?25:0);}
  /* 底線留兩個兵，對方不容易升王 */U br=s?b->m[1]&0xffULL:b->m[0]&0xff00000000000000ULL;if(k0+k1==0||tot>10){int c=POP(br);w+=c==0?-14:c>=2?10:0;}v+=s?-w:w;}
 /* 領先時換子有利 */if(tot){int df=(n0+k0)-(n1+k1);v+=df*(24-tot)*3;}
 /* 單角和棋傾向：王對王差一個很難贏 */if(tot<7&&k0&&k1){int df=(n0+k0)-(n1+k1);if(df<2&&df>-2)v=v/2;}
 return b->s?-v:v;}
static long long nodes;static double stopAt;static int stopd;
typedef struct{u32 k;short s;i8 d,f,a,b;i8 pad[2];}TT;
#define TS (1<<19)
static TT tt[TS];static U hist[256];static int hn;
static inline U hs(const B*b){U h=b->m[0]*0x9E3779B97F4A7C15ULL;h^=h>>31;h+=b->m[1]*0xC2B2AE3D27D4EB4FULL;h^=h>>29;h*=0xBF58476D1CE4E5B9ULL;h+=b->k[0]*0x94D049BB133111EBULL+b->k[1]*0xD6E8FEB86659FD93ULL+b->s*0xABC98388FB8FAC03ULL;h^=h>>30;h*=0xBF58476D1CE4E5B9ULL;return h^h>>32;}
#define MATE 30000
static int hh[64][64];
static int ab(const B*b,int d,int al,int be,int ply){nodes++;if(!(nodes&2047)&&now()>stopAt)stopd=1;if(stopd)return 0;U h=hs(b);if(ply){for(int i=hn+ply-2;i>=0;i-=2)if(hist[i]==h)return 0;}M L[64];int n=gen(b,L);if(!n)return -MATE+ply;int cap=L[0].c!=0;if(d<=0&&!cap||ply>90)return eval(b);if(cap&&d<1)d=1;if(n==1&&ply<60)d++;
 TT*t=&tt[h&(TS-1)];u32 k=h>>32;int ha=-1,hb=-1;if(t->k==k&&t->f){ha=t->a;hb=t->b;if(t->d>=d&&ply){int s=t->s;if(s>29000)s-=ply;else if(s<-29000)s+=ply;if(t->f==1||(t->f==2&&s>=be)||(t->f==3&&s<=al))return s;}}
 int S[64];for(int i=0;i<n;i++){S[i]=L[i].f==ha&&L[i].t==hb?1<<28:POP(L[i].c)*5000000+L[i].pr*3000000+hh[L[i].f][L[i].t];}hist[hn+ply]=h;int best=-MATE*2,a0=al,bi=0;for(int i=0;i<n;i++){int z=i;for(int j=i+1;j<n;j++)if(S[j]>S[z])z=j;if(z!=i){M q=L[z];L[z]=L[i];L[i]=q;int y=S[z];S[z]=S[i];S[i]=y;}B c=mk(b,&L[i]);int v;if(!i)v=-ab(&c,d-1,-be,-al,ply+1);else{int r=d>3&&i>3&&!cap&&!L[i].pr?1+(i>7):0;v=-ab(&c,d-1-r,-al-1,-al,ply+1);if(v>al&&r)v=-ab(&c,d-1,-al-1,-al,ply+1);if(v>al&&v<be)v=-ab(&c,d-1,-be,-al,ply+1);}if(stopd)return 0;if(v>best){best=v;bi=i;if(v>al){al=v;if(v>=be){if(!cap){hh[L[i].f][L[i].t]+=d*d;}break;}}}}
 int s=best;if(s>29000)s+=ply;else if(s<-29000)s-=ply;t->k=k;t->s=s;t->d=d>120?120:d;t->f=best>=be?2:best>a0?1:3;t->a=L[bi].f;t->b=L[bi].t;return best;}
static struct{M m;int s,d,n;M pv[12];}RS[64];static int RN,RD;
static int pvl(B b,M*o,int mx){int n=0;while(n<mx){U h=hs(&b);TT*t=&tt[h&(TS-1)];if(t->k!=(u32)(h>>32)||!t->f)break;M L[64];int c=gen(&b,L),i;for(i=0;i<c;i++)if(L[i].f==t->a&&L[i].t==t->b)break;if(i==c)break;o[n++]=L[i];b=mk(&b,&L[i]);}return n;}
static int root(const B*b,double ms,int md,int multi){init();nodes=0;stopd=0;stopAt=now()+ms;RN=RD=0;for(int i=0;i<64;i++)for(int j=0;j<64;j++)hh[i][j]=0;M L[64];int n=gen(b,L);if(!n)return 0;if(multi>n)multi=n;if(md<=0)md=60;hist[hn]=hs(b);
 for(int d=1;d<=md;d++){M C[64];int CS[64],cn=0;for(int i=0;i<n;i++){B c=mk(b,&L[i]);int th=cn>=multi?CS[multi-1]:-MATE*2,v;if(th>-MATE*2){v=-ab(&c,d-1,-th-1,-th,1);if(!stopd&&v>th)v=-ab(&c,d-1,-MATE*2,MATE*2,1);}else v=-ab(&c,d-1,-MATE*2,MATE*2,1);if(stopd)break;int p=cn;while(p>0&&CS[p-1]<v){C[p]=C[p-1];CS[p]=CS[p-1];p--;}C[p]=L[i];CS[p]=v;cn++;}
  if(stopd&&(RN||!cn))break;if(cn==n)for(int i=0;i<n;i++)L[i]=C[i];RN=cn<multi?cn:multi;RD=d;for(int i=0;i<RN;i++){RS[i].m=C[i];RS[i].s=CS[i];RS[i].d=d;RS[i].pv[0]=C[i];RS[i].n=1+pvl(mk(b,&C[i]),RS[i].pv+1,10);}if(stopd)break;if(n==1&&d>8)break;if(CS[0]>29000&&MATE-CS[0]<=d)break;if(CS[0]<-29000&&MATE+CS[0]<=d)break;}
 if(!RN){RS[0].m=L[0];RS[0].s=0;RS[0].n=1;RS[0].pv[0]=L[0];RN=1;}return RN;}
#ifndef NATIVE
static u32 io[10+512];static int out[4+8*160];EX u32*iop(void){return io;}EX int*outp(void){return out;}
/* io：先手兵、先手王、後手兵、後手王（各兩個 32 位元）、輪到誰、歷史局面數、歷史（同格式，每個 9 個數） */
static B rd(const u32*p){B b;b.m[0]=p[0]|(U)p[1]<<32;b.k[0]=p[2]|(U)p[3]<<32;b.m[1]=p[4]|(U)p[5]<<32;b.k[1]=p[6]|(U)p[7]<<32;b.s=p[8];return b;}
static int*wm(int*o,const M*m){*o++=m->f;*o++=m->n;for(int i=0;i<m->n;i++)*o++=m->p[i];return o;}
EX int think(double ms,int depth,int multi){init();hn=io[9];if(hn>50)hn=50;for(int i=0;i<hn;i++){B q=rd(io+10+i*9);hist[i]=hs(&q);}B b=rd(io);int n=root(&b,ms,depth,multi>8?8:multi);out[0]=n;out[1]=RD;out[2]=0;out[3]=nodes/1000;for(int i=0;i<n;i++){int*o=out+4+i*160;*o++=RS[i].s;*o++=RS[i].n;for(int j=0;j<RS[i].n;j++)o=wm(o,&RS[i].pv[j]);}return n;}
#else
static B start(void){B b;memset(&b,0,sizeof b);for(int r=0;r<8;r++)for(int f=0;f<8;f++)if((r+f)&1){if(r<3)b.m[1]|=1ULL<<(r*8+f);if(r>4)b.m[0]|=1ULL<<(r*8+f);}b.s=0;return b;}
static long pf(const B*b,int d){M L[64];int n=gen(b,L);if(d==1)return n;long t=0;for(int i=0;i<n;i++){B c=mk(b,&L[i]);t+=pf(&c,d-1);}return t;}
int main(int c,char**v){init();B b=start();for(int d=1;d<10;d++)printf("%d %ld\n",d,pf(&b,d));double t=now();root(&b,4000,0,3);printf("深 %d 節點 %lldk %.0fms 分 %d %d→%d\n",RD,nodes/1000,now()-t,RS[0].s,RS[0].m.f,RS[0].m.t);
 /* 對弈：時間多的一方要贏 */int w=0,l=0,dr=0;srand(3);for(int g=0;g<30;g++){B b=start();hn=0;int r=0,i;for(i=0;i<160;i++){M L[64];int n=gen(&b,L);if(!n){r=b.s==0?-1:1;break;}M m;if(i<6)m=L[rand()%n];else{memset(tt,0,sizeof tt);root(&b,(i+g)&1?60:4,0,1);m=RS[0].m;}hist[hn++]=hs(&b);b=mk(&b,&m);}if(g&1)r=-r;/* 先手時間：(0+g)&1 */r=-r;if(r>0)w++;else if(r<0)l++;else dr++;}printf("60ms 對 4ms：勝 %d 負 %d 和 %d\n",w,l,dr);return 0;}
#endif
