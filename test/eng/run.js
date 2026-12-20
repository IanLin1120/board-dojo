// 在 CI 用 qemu 跑 Edax、Rapfi，把原始輸出存下來（test/eng/out），供 App 端解析測試
const {spawn} = require('child_process'), fs = require('fs'), D = __dirname, R = D + '/../..', L = R + '/app/src/main/jniLibs/arm64-v8a/', E = fs.realpathSync(R + '/engines') + '/', O = D + '/out/';
fs.copyFileSync(R + '/web/rapfi.toml', E + 'rapfi.toml');
const run = (name, lib, args, steps, cwd) => new Promise(res => { const t0 = Date.now(), p = spawn('qemu-aarch64', [L + lib, ...args], {cwd: cwd || E}); let o = ''; const ad = d => { o += d; }; p.stdout.on('data', ad); p.stderr.on('data', ad); p.on('exit', c => { fs.writeFileSync(O + name + '.txt', o + `\n# exit ${c} ${Date.now() - t0}ms\n`); res(o); });
  (async () => { for (const [cmd, ok, to] of steps) { const n = o.length; o += `«${cmd.replace(/\n/g, '⏎')}»\n`; p.stdin.write(cmd + '\n'); const t = Date.now(); while (!ok(o.slice(n)) && Date.now() - t < (to || 60000)) await new Promise(r => setTimeout(r, 50)); o += `# ${Date.now() - t}ms\n`; } p.stdin.end(); setTimeout(() => p.kill(), 8000); })(); });
const gt = k => s => (s.slice(s.indexOf('»')).match(/^>$/gm) || []).length >= k, mv = s => /^\d+,\d+\s*$/m.test(s.slice(s.indexOf('»')));
(async () => {
  const S0 = '---------------------------OX------XO---------------------------', e = ['-eval-file', E + 'edax-eval.dat', '-book-usage', 'off', '-ponder', 'off', '-n', '2', '-h', '20', '-verbose', '0', '-mode', '3'];
  const a = await run('edax', 'libedax.so', e, [['level 12\nsetboard ' + S0 + ' X\nhint 3\n#\n#', gt(4)], ['level 16\nsetboard ---O------OOX----OXXX--OOXOXOO-OOXXOXO-OOOXOX----XOX------O-X--- X\nhint 3\n#\n#', gt(4), 120000], ['move-time 2\nsetboard ---O------OOX----OXXX--OOXOXOO-OOXXOXO-OOOXOX----XOX------O-X--- O\nhint 1\n#\n#', gt(4)], ['level 30\nsetboard ' + S0 + ' X\nhint 3', () => false, 1500], ['stop\n#\n#', gt(4), 5000], ['quit', () => false, 300]]);
  const out = [];
  for (const v of ['armv8', 'dp']) out.push(await run('rapfi_' + v, 'librapfi_' + v + '.so', ['--config', E + 'rapfi.toml'], [['START 15\nINFO SHOW_DETAIL 2\nINFO THREAD_NUM 2\nINFO MAX_MEMORY 67108864\nINFO TIMEOUT_MATCH 0\nINFO TIMEOUT_TURN 3000\nINFO RULE 0', s => /OK/.test(s), 20000],
    ['YXBOARD\n7,7,2\n7,8,1\n8,8,2\nDONE\nYXNBEST 3', mv], ['INFO RULE 4\nYXBOARD\n7,7,1\n7,8,2\n8,8,1\n6,6,2\nDONE\nYXNBEST 3', mv], ['INFO RULE 1\nYXBOARD\n7,7,1\n0,0,2\n8,8,1\n0,1,2\n6,6,1\n0,2,2\nDONE\nYXNBEST 3', mv], ['INFO RULE 4\nYXBOARD\nDONE\nYXNBEST 1', mv], ['INFO TIMEOUT_TURN 60000\nINFO RULE 4\nYXBOARD\n7,7,1\n7,8,2\nDONE\nYXNBEST 3', () => false, 2000], ['YXSTOP', mv, 8000], ['END', () => false, 300]]));
  process.exit(/^\s*\d+(@\d+%)?\s.*[a-hA-H][1-8]/m.test(a) && out.every(mv) ? 0 : 1);
})();
