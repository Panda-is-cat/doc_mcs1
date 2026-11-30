/* MC 模组服指南 · 运维模式开关（注入顶栏，与明暗切换同风格，不做认证） */
(function () {
  var KEY = "mcs1-ops-mode";

  // lucide "wrench" 图标（与顶栏其余 lucide 图标一致）
  var ICON =
    '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
    '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>' +
    "</svg>";

  function apply(on) {
    document.documentElement.classList.toggle("ops-mode", on);
  }

  // 首屏先应用本地偏好，避免闪烁
  try {
    apply(window.localStorage.getItem(KEY) === "1");
  } catch (e) { /* localStorage 不可用时忽略 */ }

  function sync(btn) {
    var on = document.documentElement.classList.contains("ops-mode");
    btn.setAttribute("aria-pressed", on ? "true" : "false");
    btn.title = on
      ? "运维模式：开（点击关闭，页面切回玩家视角）"
      : "运维模式：关（点击开启，页面显示维护视角内容）";
    btn.setAttribute("aria-label", btn.title);
  }

  function mount() {
    if (document.querySelector("button.ops-mode-toggle")) return;
    var inner = document.querySelector(".md-header__inner");
    if (!inner) return;
    var palette = inner.querySelector('[data-md-component="palette"]');
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "md-header__button md-icon ops-mode-toggle";
    btn.innerHTML = ICON;
    btn.addEventListener("click", function () {
      var next = !document.documentElement.classList.contains("ops-mode");
      try {
        window.localStorage.setItem(KEY, next ? "1" : "0");
      } catch (e) { /* ignore */ }
      apply(next);
      sync(btn);
    });
    sync(btn);
    if (palette && palette.parentNode === inner) {
      palette.insertAdjacentElement("afterend", btn);
    } else {
      inner.appendChild(btn);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", mount);
  } else {
    mount();
  }
  // 兼容 zensical 的 instant 导航：头部若被替换则重新挂载
  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(function () {
      apply(window.localStorage.getItem(KEY) === "1");
      mount();
    });
  }
})();
