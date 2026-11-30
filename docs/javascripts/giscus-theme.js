/* MC 模组服指南 · Giscus 评论区主题同步（跟随本站明暗切换，而非 preferred_color_scheme）
 *
 * 本站是 Zensical（mkdocs-material 系主题体系）：明暗三态切换改的是
 *   <body data-md-color-scheme="default|slate">    （default=亮色，slate=暗色）
 * 而不是 <html data-theme>。本脚本：
 *   1. 在 giscus 的 <script> 执行前把 data-theme 改成当前站内主题（避免闪烁）；
 *   2. 等待 iframe.giscus-frame 出现后 postMessage 同步一次；
 *   3. MutationObserver 监听 body 的 data-md-color-scheme / class，切换时实时同步；
 *   4. zensical instant 导航后重新同步（document$.subscribe）。
 */
(function () {
  var GISCUS_ORIGIN = "https://giscus.app";

  function isDark() {
    var el = document.body || document.documentElement;
    var scheme = el.getAttribute("data-md-color-scheme") ||
                 document.documentElement.getAttribute("data-md-color-scheme") ||
                 (el.dataset && el.dataset.mdColorScheme) || "";
    return String(scheme).toLowerCase() === "slate";
  }

  function giscusTheme() {
    return isDark() ? "dark" : "light";
  }

  // 1) 抢在 giscus <script> 真正执行前改写它的 data-theme（本地 classic script 通常先于远程 async 执行）
  function presetScriptTheme() {
    var scripts = document.querySelectorAll('script[src*="giscus.app/client.js"]');
    for (var i = 0; i < scripts.length; i++) {
      scripts[i].setAttribute("data-theme", giscusTheme());
    }
  }

  // 2) 找到 giscus iframe 并推送主题；找到并发送成功返回 true
  function syncGiscusTheme() {
    var iframe = document.querySelector("iframe.giscus-frame");
    if (!iframe || !iframe.contentWindow) return false;
    iframe.contentWindow.postMessage(
      { giscus: { setConfig: { theme: giscusTheme() } } },
      GISCUS_ORIGIN
    );
    return true;
  }

  // giscus iframe 是异步生成的，出现之前按节奏重试（最长约 6 秒）
  var attempts = 0;
  var MAX_ATTEMPTS = 40;
  function retrySync() {
    attempts += 1;
    if (syncGiscusTheme() || attempts >= MAX_ATTEMPTS) return;
    window.setTimeout(retrySync, 150);
  }

  function startSyncCycle() {
    attempts = 0;
    presetScriptTheme();
    retrySync();
  }

  // 3) 监听站内主题切换（按钮翻转 body 上的 data-md-color-scheme）
  function observeThemeChanges() {
    var observer = new MutationObserver(function () {
      presetScriptTheme();
      // 立即同步；iframe 尚未出现时走重试
      if (!syncGiscusTheme()) retrySync();
    });
    var target = document.body || document.documentElement;
    observer.observe(target, { attributes: true, attributeFilter: ["data-md-color-scheme", "class"] });
    if (document.documentElement !== target) {
      observer.observe(document.documentElement, { attributes: true, attributeFilter: ["data-md-color-scheme", "class"] });
    }
  }

  presetScriptTheme();
  observeThemeChanges();

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", startSyncCycle);
  } else {
    startSyncCycle();
  }
  window.addEventListener("load", function () {
    presetScriptTheme();
    if (!syncGiscusTheme()) retrySync();
  });

  // 4) 兼容 zensical instant 导航：换页后重新预设并同步
  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(function () {
      startSyncCycle();
    });
  }
})();
