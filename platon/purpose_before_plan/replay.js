"use strict";
(() => {
  const events = window.PLATON_EVENTS;
  const $ = id => document.getElementById(id);
  const screen = $("screen"), bubble = $("bubble");
  const mode = $("mode"), speed = $("speed"), notes = $("notes");
  let index=0, chars=0, timer=null, playing=false, noteShown=false;
  $("seek").max=events.length-1;
  const stop=()=>{clearTimeout(timer);timer=null;playing=false;$("play").textContent="再生";};
  function render(){
    screen.replaceChildren();
    for(let i=0;i<=index;i++){
      const e=events[i], head=document.createElement("div"), line=document.createElement("div");
      head.className="speaker"; head.textContent=e.speaker;
      line.className="line"; line.textContent=i===index?Array.from(e.text).slice(0,chars).join(""):e.text;
      screen.append(head,line);
    }
    const e=events[index];
    bubble.hidden=!(notes.checked&&noteShown&&e.commentary);
    bubble.textContent=bubble.hidden?"":"解説： "+e.commentary;
    $("seek").value=index;$("count").textContent=(index+1)+" / "+events.length;
    $("prev").disabled=index===0;$("next").disabled=index===events.length-1;
    screen.scrollTop=screen.scrollHeight;
  }
  function jump(i,complete=true){
    stop();index=Math.max(0,Math.min(events.length-1,i));
    chars=complete?Array.from(events[index].text).length:0;noteShown=complete;render();
  }
  function later(fn,ms){timer=setTimeout(fn,ms/Number(speed.value));}
  function advance(){
    if(index===events.length-1){stop();return;}
    index++;chars=0;noteShown=false;render();tick();
  }
  function tick(){
    if(!playing)return;
    const e=events[index], length=Array.from(e.text).length;
    if(chars<length){chars=Math.min(length,chars+2);render();later(tick,22);return;}
    if(!noteShown&&notes.checked&&e.commentary){
      noteShown=true;render();
      if(mode.value==="semi"){stop();return;}
      later(advance,Math.max(1800,e.commentary.length*80));return;
    }
    later(advance,500);
  }
  $("play").onclick=()=>{
    if(playing){stop();return;}
    if(mode.value==="manual")mode.value="semi";
    if(index===events.length-1&&chars===Array.from(events[index].text).length)jump(0,false);
    playing=true;$("play").textContent="停止";tick();
  };
  $("reset").onclick=()=>jump(0,false);
  $("prev").onclick=()=>jump(index-1);
  $("next").onclick=()=>jump(index+1);
  $("seek").oninput=e=>jump(Number(e.target.value));
  mode.onchange=()=>{if(mode.value==="manual")stop();};
  notes.onchange=render;
  jump(0,false);
})();
