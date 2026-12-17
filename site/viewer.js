// A screenshot or recording opens at its own size over the page, and a click or Escape closes it.
(function () {
  var viewer = document.querySelector(".viewer");
  if (!viewer) return;
  var frame = viewer.querySelector(".viewer-frame");

  document.querySelectorAll("a.shot-link").forEach(function (link) {
    link.addEventListener("click", function (event) {
      if (event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      var shot = link.querySelector("img, video");
      var shown = document.createElement(shot.tagName.toLowerCase());
      ["alt", "aria-label", "poster", "width", "height"].forEach(function (name) {
        if (shot.hasAttribute(name)) shown.setAttribute(name, shot.getAttribute(name));
      });
      if (shown.tagName === "VIDEO") {
        shown.muted = true;
        shown.loop = true;
        shown.playsInline = true;
      }
      shown.src = link.href;
      frame.replaceChildren(shown);
      viewer.showModal();
      if (shown.tagName === "VIDEO") shown.play().catch(function () {});
    });
  });

  viewer.addEventListener("click", function () {
    viewer.close();
  });
  viewer.addEventListener("close", function () {
    frame.replaceChildren();
  });
})();
