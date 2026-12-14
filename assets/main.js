/* KIM / HAZELLANG — copy WeChat + year */
(function () {
  "use strict";

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var input = document.createElement("textarea");
      input.value = text;
      input.setAttribute("readonly", "");
      input.style.position = "fixed";
      input.style.top = "-1000px";
      document.body.appendChild(input);
      input.select();
      var copied = false;
      try {
        copied = document.execCommand("copy");
      } catch (error) {
        copied = false;
      }
      document.body.removeChild(input);
      copied ? resolve() : reject(new Error("copy failed"));
    });
  }

  Array.prototype.slice.call(document.querySelectorAll("[data-copy]")).forEach(function (button) {
    var label = button.querySelector(".copy-label") || button.querySelector("span");
    var original = label ? label.textContent : "";
    var timer;

    button.addEventListener("click", function () {
      var value = button.getAttribute("data-copy");

      copyText(value).then(
        function () {
          button.classList.add("is-copied");
          if (label) label.textContent = "已复制";
        },
        function () {
          if (label) label.textContent = "手动复制 " + value;
        }
      );

      window.clearTimeout(timer);
      timer = window.setTimeout(function () {
        button.classList.remove("is-copied");
        if (label) label.textContent = original;
      }, 1800);
    });
  });
})();
