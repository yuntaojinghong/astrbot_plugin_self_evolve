(() => {
 const scenes = [
  [
    "反馈学习",
    "以后能不能再简短一点？",
    "记录一条关于回复长度的反馈",
    "同群样本达到门槛后才调整表达。单次反馈不会改写整个群的风格。"
  ],
  [
    "更正偏好",
    "我现在改喝乌龙茶了。",
    "发送 /忆核 更正 1 我喜欢乌龙茶",
    "更正后，模型召回到新记忆时，自进化会让本人的旧经验让位。"
  ],
  [
    "撤回调整",
    "这次学习结果不合适",
    "查看变更记录，选择要恢复的版本",
    "管理员可以检查来源并回滚。忆核的个人记忆由本人另行管理。"
  ]
];
 const guide = document.querySelector(".walkthrough");
 const buttons = [...guide.querySelectorAll(".paths button")];
 function change(idx) {
   buttons.forEach((button,j)=>button.setAttribute("aria-pressed",String(j===idx)));
   const [,incoming,outgoing,reason] = scenes[idx];
   guide.querySelector(".incoming").textContent=incoming;
   guide.querySelector(".outgoing").textContent=outgoing;
   guide.querySelector(".reason").textContent=reason;
   if (!matchMedia("(prefers-reduced-motion: reduce)").matches)
     guide.querySelector(".exchange").animate?.([{opacity:.4,transform:"translateY(4px)"},{opacity:1,transform:"none"}],{duration:240});
 }
 buttons.forEach((button,j)=>button.onclick=()=>change(j));
 change(0);
 const cover = document.querySelector(".signal, .hero");
 cover.onpointermove = e => {
   const box=cover.getBoundingClientRect();
   cover.style.setProperty("--drift", ((e.clientX-box.left)/box.width-.5)*18+"px");
 };
 cover.onpointerleave = ()=>cover.style.setProperty("--drift","0px");

 const tour=document.getElementById("tour");
 const guideBtn=document.getElementById("runGuide");
 guideBtn.onclick=()=>{
   tour.hidden=!tour.hidden;
   guideBtn.setAttribute("aria-expanded", String(!tour.hidden));
   guideBtn.textContent=tour.hidden?"试一试　↗":"收起演示　↑";
 };
 const read = selector=>document.querySelector(selector)?.textContent.trim()||"";
 function measure(){
  const n=read(".learning-health strong");
  return n?[n,read(".learning-health span")]:[read(".panel-head h2")||"学习记录","按群查看反馈与变更依据。"];
 }
 function refresh(){
   const values=measure();
   if(!values)return;
   document.querySelector("#liveTitle").textContent=values[0];
   document.querySelector("#liveNote").textContent=values[1];
 }
 const host=document.querySelector("#content");
 if(host)new MutationObserver(refresh).observe(host,{childList:true,subtree:true,characterData:true});
 refresh();
})();
