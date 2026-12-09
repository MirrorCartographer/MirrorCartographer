import {existsSync,readFileSync,readdirSync,writeFileSync} from 'node:fs';
import {join,dirname,relative,resolve,sep} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=resolve('site');
function walk(dir){return readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(join(dir,e.name)):e.isFile()&&e.name.endsWith('.html')?[join(dir,e.name)]:[])}
export function insertBridge(html,path,siteRoot=root){
 if(!/<\/body>/i.test(html)||/data-mc-maze-return/.test(html))return html;
 const file=resolve(siteRoot,path),index=resolve(siteRoot,'index.html');
 if(file===index||path.replaceAll('\\','/').startsWith('legacy-entrance/'))return html;
 const toRoot=relative(dirname(file),index).split(sep).join('/');
 const href=toRoot.startsWith('.')?toRoot:'./'+toRoot;
 const css='<style data-mc-maze-return>.mc-maze-return{position:fixed;z-index:2147483000;left:max(8px,env(safe-area-inset-left));bottom:max(8px,env(safe-area-inset-bottom));display:grid;place-items:center;box-sizing:border-box;width:44px;height:44px;color:#ead8ae!important;background:#203b30f2!important;border:1px solid #b9a982!important;border-radius:22px 22px 5px 5px;box-shadow:0 3px 12px #091d1955!important;text-decoration:none!important;opacity:.88;touch-action:manipulation;transition:opacity .16s,box-shadow .16s}.mc-maze-return svg{display:block;width:27px;height:27px;max-width:none;max-height:none;pointer-events:none;fill:none;stroke:currentColor;stroke-width:1.1;stroke-linecap:round;stroke-linejoin:round}.mc-maze-return:hover,.mc-maze-return:focus-visible{opacity:1;box-shadow:0 3px 16px #091d1980;outline:2px solid #f2d5a0;outline-offset:3px}@media print{.mc-maze-return{display:none!important}}@media(prefers-reduced-motion:reduce){.mc-maze-return{transition:none!important}}</style>';
 const link=`<a data-mc-maze-return class="mc-maze-return" href="${href}" aria-label="Return to the living labyrinth" title="Return to the country"><svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path d="M5 26V14a11 11 0 0 1 22 0v12M10 26V14a6 6 0 0 1 12 0v12M16 7v19M3 26h26M10 19l6-5 6 5"/></svg></a>`;
 const injected=/<\/head>/i.test(html)?html.replace(/<\/head>/i,css+'</head>'):css+html;
 return injected.replace(/<\/body>/i,link+'</body>');
}
export function run(rootDir=root){let total=0;for(const file of walk(rootDir)){const path=relative(rootDir,file).split(sep).join('/'),html=readFileSync(file,'utf8');if(!html.includes('</body>'))continue;const changed=insertBridge(html,path,rootDir);if(changed!==html){writeFileSync(file,changed);total++}}return total}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url))console.log(JSON.stringify({labyrinthReturnBridges:run()}));