(function () {
  var page = document.querySelector(".events-page");
  if (!page) return;

  var cards = [].slice.call(page.querySelectorAll(".event-card[data-date]"));
  if (!cards.length) return;

  var now = new Date();
  var today =
    now.getFullYear() +
    "-" +
    String(now.getMonth() + 1).padStart(2, "0") +
    "-" +
    String(now.getDate()).padStart(2, "0");

  cards.sort(function (a, b) {
    var dateA = a.getAttribute("data-date") || "";
    var dateB = b.getAttribute("data-date") || "";
    var pastA = dateA < today;
    var pastB = dateB < today;
    if (pastA !== pastB) return pastA ? 1 : -1;
    if (dateA === dateB) return 0;
    return dateA < dateB ? -1 : 1;
  });

  cards.forEach(function (card) {
    page.appendChild(card);
  });
})();
