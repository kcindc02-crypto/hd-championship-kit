(function(){
  // HD Extract v0.1 - run on Ratings / IQ / Stats pages while logged in
  // Preserves potential colors which copy-paste loses
  function colorOf(td){
    let f=td.querySelector('font');
    if(f){return f.getAttribute('color')||f.style.color||'';}
    let el=td;
    // walk up for styled spans
    let s=td.querySelector('span[style]');
    if(s) return s.getAttribute('style');
    return window.getComputedStyle(td).color;
  }
  let tables=[...document.querySelectorAll('table')];
  // pick largest table (ratings grid)
  tables.sort((a,b)=>b.querySelectorAll('tr').length-a.querySelectorAll('tr').length);
  let t=tables[0];
  let rows=[...t.querySelectorAll('tr')].map(tr=>[...tr.querySelectorAll('td,th')].map(td=>({t:td.innerText.trim(),c:colorOf(td),html:td.innerHTML.slice(0,200)})));
  let out={url:location.href,title:document.title,extractedAt:new Date().toISOString(),rows};
  let s=JSON.stringify(out);
  navigator.clipboard.writeText(s).then(()=>alert('HD Extract: '+rows.length+' rows copied. Paste JSON to your assistant / save to examples/'));
  console.log(out);
})();
