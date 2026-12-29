import p from 'puppeteer-core'
const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--allow-file-access-from-files']})
const g=await b.newPage();await g.setViewport({width:2048,height:2048});await g.goto('file://'+encodeURI(process.argv[2]));await g.evaluate(()=>document.fonts.ready);await g.screenshot({path:process.argv[3]});b.process().kill('SIGKILL');process.exit(0)
