const fs=require('fs');const D=__dirname+'/../../web/eng/';const src=['e0_search','e1_chess','e2_xq','e3_go','e4_mj','e5_gen'].map(f=>fs.readFileSync(D+f+'.js','utf8')).join('\n');
module.exports=new Function(src+';return {mkRand,Chess,Xiangqi,makeSearch,GoBoard,GoMCTS,goSolve,goTactic,MJ,mjShanten,mjUke,mjTai,mjDiscards,MjGame,mjClaims,mjAiDiscard,mjAiClaim,mjClaimEval,genGo,genMJ,genDaily}')();
