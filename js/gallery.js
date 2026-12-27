(function () {
  var strip = document.querySelector(".gallery-strips");
  var buttons = [].slice.call(document.querySelectorAll(".gallery-strips button"));
  var box = document.getElementById("lightbox");
  if (!strip || !buttons.length || !box) return;

  var mobileQuery = window.matchMedia("(max-width: 767px)");
  var resizeTimer = 0;

  function aspectOf(btn) {
    var img = btn.querySelector("img");
    var width = img.naturalWidth || Number(img.getAttribute("width")) || 1;
    var height = img.naturalHeight || Number(img.getAttribute("height")) || 1;
    return width / height;
  }

  function clearRows() {
    buttons.forEach(function (btn) {
      btn.style.width = "";
      btn.style.height = "";
      strip.appendChild(btn);
    });
    [].slice.call(strip.querySelectorAll(".gallery-row")).forEach(function (row) {
      row.remove();
    });
  }

  function layoutGallery() {
    clearRows();
    if (mobileQuery.matches) {
      strip.classList.add("is-stacked");
      return;
    }

    strip.classList.remove("is-stacked");
    var width = strip.clientWidth;
    var gap = 20;
    var desktop = width >= 1000;
    var target = desktop ? 420 : 280;
    var rows = [];
    var row = [];
    var aspectSum = 0;

    function rowHeight(count, sum) {
      return (width - gap * (count - 1)) / sum;
    }

    buttons.forEach(function (btn) {
      var ar = aspectOf(btn);
      row.push({ btn: btn, ar: ar });
      aspectSum += ar;
      var height = rowHeight(row.length, aspectSum);
      var closeRow = false;
      if (desktop) {
        closeRow = row.length >= 2 && (height <= 560 || row.length >= 3);
      } else {
        closeRow = row.length > 1 && aspectSum * target + gap * (row.length - 1) >= width;
      }
      if (closeRow) {
        rows.push(row);
        row = [];
        aspectSum = 0;
      }
    });
    if (row.length) rows.push(row);

    rows.forEach(function (rowItems, rowIndex) {
      var rowEl = document.createElement("div");
      rowEl.className = "gallery-row";
      var sum = rowItems.reduce(function (total, item) {
        return total + item.ar;
      }, 0);
      var gaps = gap * (rowItems.length - 1);
      var height = (width - gaps) / sum;
      var justify = true;
      if (rowIndex === rows.length - 1 && height > target * 1.2) {
        height = target;
        justify = false;
      }

      var used = 0;
      rowItems.forEach(function (item, index) {
        var itemWidth = height * item.ar;
        if (justify && index === rowItems.length - 1) {
          itemWidth = width - gaps - used;
        }
        item.btn.style.width = itemWidth + "px";
        item.btn.style.height = height + "px";
        used += itemWidth;
        rowEl.appendChild(item.btn);
      });
      strip.appendChild(rowEl);
    });
  }

  layoutGallery();
  window.addEventListener("resize", function () {
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(layoutGallery, 80);
  });
  buttons.forEach(function (btn) {
    var img = btn.querySelector("img");
    if (!img.complete) {
      img.addEventListener("load", layoutGallery);
    }
  });

  var image = box.querySelector("img");
  var caption = box.querySelector(".lightbox-caption");
  var index = 0;
  var startX = 0;
  var startY = 0;
  var tracking = false;
  var swiped = false;

  function show(i) {
    index = (i + buttons.length) % buttons.length;
    var btn = buttons[index];
    var img = btn.querySelector("img");
    image.classList.add("is-switching");
    image.src = img.currentSrc || img.src;
    image.alt = img.alt;
    caption.textContent = img.alt;
    box.classList.add("open");
    box.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }

  function hide() {
    box.classList.remove("open");
    box.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }

  image.addEventListener("load", function () {
    image.classList.remove("is-switching");
  });

  buttons.forEach(function (btn, i) {
    btn.addEventListener("click", function () {
      show(i);
    });
  });

  box.querySelector(".lightbox-close").addEventListener("click", hide);
  box.querySelector(".lightbox-prev").addEventListener("click", function (event) {
    event.stopPropagation();
    show(index - 1);
  });
  box.querySelector(".lightbox-next").addEventListener("click", function (event) {
    event.stopPropagation();
    show(index + 1);
  });

  box.addEventListener("click", function (event) {
    if (swiped) {
      swiped = false;
      return;
    }
    if (event.target === box) hide();
  });

  document.addEventListener("keydown", function (event) {
    if (!box.classList.contains("open")) return;
    if (event.key === "Escape") hide();
    if (event.key === "ArrowLeft") {
      event.preventDefault();
      show(index - 1);
    }
    if (event.key === "ArrowRight") {
      event.preventDefault();
      show(index + 1);
    }
  });

  box.addEventListener("touchstart", function (event) {
    if (!box.classList.contains("open") || event.changedTouches.length !== 1) return;
    tracking = true;
    startX = event.changedTouches[0].clientX;
    startY = event.changedTouches[0].clientY;
  }, { passive: true });

  box.addEventListener("touchend", function (event) {
    if (!tracking) return;
    tracking = false;
    var dx = event.changedTouches[0].clientX - startX;
    var dy = event.changedTouches[0].clientY - startY;
    if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy)) return;
    swiped = true;
    if (dx < 0) show(index + 1);
    else show(index - 1);
  }, { passive: true });
})();
