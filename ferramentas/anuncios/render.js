const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async()=>{
  const out=process.argv[2]||'anim_preview.mp4', audio=process.argv[3];
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+process.cwd()+'/anim.html'); await p.waitForLoadState('networkidle'); await p.evaluate(()=>document.fonts.ready);
  const [DUR,FPS]=await p.evaluate(()=>[window.DUR,window.FPS]);
  const args=['-y','-f','image2pipe','-framerate',String(FPS),'-i','-'];
  if(audio) args.push('-i',audio);
  args.push('-c:v','libx264','-pix_fmt','yuv420p','-preset','medium','-crf','20','-r',String(FPS));
  if(audio) args.push('-c:a','aac','-b:a','192k','-shortest'); else args.push('-an');
  args.push(out);
  const ff=spawn('ffmpeg',args,{stdio:['pipe','ignore','inherit']});
  const N=Math.round(DUR*FPS);
  for(let i=0;i<N;i++){ await p.evaluate(t=>renderAt(t),i/FPS); const buf=await p.screenshot({type:'jpeg',quality:92}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('ok',N);
})();
