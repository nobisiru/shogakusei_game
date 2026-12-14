import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.mjs";
const ready=(async()=>{
  const py=await loadPyodide({indexURL:"https://cdn.jsdelivr.net/pyodide/v0.27.7/full/"});
  const res=await fetch(new URL("./analysis_engine.py?v=1",import.meta.url),{cache:"no-cache"});
  if(!res.ok)throw Error("Python source unavailable");
  py.runPython(await res.text());
  const count=py.runPython("selftest()");
  return {py,count};
})();
ready.then(({count})=>self.postMessage({type:"ready",count})).catch(()=>self.postMessage({type:"init-error"}));
self.onmessage=async({data})=>{
  if(data.type!=="analyze")return;
  try {
    const {py}=await ready;
    const fn=py.globals.get("analyze_json");
    try{self.postMessage({type:"result",id:data.id,result:JSON.parse(fn(JSON.stringify(data.payload)))})}
    finally{fn.destroy()}
  }catch(e){self.postMessage({type:"error",id:data.id})}
};
