/* MC 模组服指南 · 运维模式开关（玩家可自行切换，不做认证） */
(function () {
  var KEY = "mc-ops-mode";

  function apply(on) {
    document.documentElement.classList.toggle("ops-mode", on);
  }

  // 首屏先读本地偏好，避免闪烁
  apply(window.localStorage.getItem(KEY) === "1");

  function render(btn) {
    var cur = document.documentElement.classList.contains("ops-mode");
    btn.textContent = cur ? "🛠 运维模式：开" : "🛠 运维模式：关";
    btn.setAttribute("aria-pressed", cur ? "true" : "false");
    btn.title = cur ? "点击关闭：隐藏运维文档入口" : "点击开启：显示运维文档入口";
  }

  function mount() {
    if (document.querySelector("button.ops-toggle")) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "ops-toggle";
    btn.addEventListener("click", function () {
      var next = !document.documentElement.classList.contains("ops-mode");
      window.localStorage.setItem(KEY, next ? "1" : "0");
      apply(next);
      render(btn);
    });
    render(btn);
    document.body.appendChild(btn);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", mount);
  } else {
    mount();
  }
})();
