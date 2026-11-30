/* 运维站默认开启运维模式（玩家站不引入本脚本） */
(function () {
  var KEY = "mc-ops-mode";
  if (window.localStorage.getItem(KEY) === null) {
    window.localStorage.setItem(KEY, "1");
    document.documentElement.classList.add("ops-mode");
  }
})();
