// Each recording loads a little before it scrolls into view, plays only while on screen, and waits for a press under reduced motion.
(function () {
  var still = window.matchMedia("(prefers-reduced-motion: reduce)");
  document.querySelectorAll(".clip").forEach(function (clip) {
    var video = clip.querySelector("video");
    var button = clip.querySelector("button");
    var wanted = !still.matches;
    var shown = false;

    function update() {
      clip.classList.toggle("paused", !wanted);
      button.setAttribute("aria-label", wanted ? button.dataset.pause : button.dataset.play);
      if (wanted && shown) {
        video.play().catch(function () {
          wanted = false;
          update();
        });
      } else {
        video.pause();
      }
    }

    button.addEventListener("click", function () {
      wanted = !wanted;
      if (wanted) video.preload = "auto";
      update();
    });

    new IntersectionObserver(function (entries) {
      if (entries[0].isIntersecting && wanted) video.preload = "auto";
    }, { rootMargin: "100% 0px" }).observe(video);

    new IntersectionObserver(function (entries) {
      shown = entries[0].isIntersecting;
      update();
    }, { rootMargin: "200px 0px" }).observe(video);

    update();
  });
})();
