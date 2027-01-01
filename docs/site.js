const dialog = document.querySelector("dialog");
document.querySelector("#zoom").onclick = () => {
  if (dialog.showModal) dialog.showModal();
  else location.href = "panel.png";
};
document.querySelector("#close").onclick = () => dialog.close();
dialog.onclick = e => { if (e.target === dialog) dialog.close(); };
document.querySelector("#copy").onclick = async e => {
  const code = document.querySelector("code");
  const button = e.currentTarget;
  try {
    await navigator.clipboard.writeText(code.textContent);
    button.textContent = "已复制";
  } catch {
    const range = document.createRange();
    range.selectNodeContents(code);
    const selection = getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    button.textContent = "请手动复制";
  }
  setTimeout(() => { button.textContent = "复制地址"; }, 2500);
};
// 保留旧版说明页的章节链接。
if (["#why","#feat","#demo","#config","#flow","#faq","#privacy","#support","#linkage","#center","#ecosystem","#commands","#how"].includes(location.hash))
  location.replace("guide.html" + location.hash);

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
})();
