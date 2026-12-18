const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///tmp/pdf/triage.html');await p.pdf({path:'/tmp/pdf/triage.pdf',format:'Letter',preferCSSPageSize:true,printBackground:true});await b.close();})();
