/* 타산지석 10호 — 통합 허브. 데이터(data/projects.json)를 DOM API(textContent)로만 그린다. */
(function () {
  "use strict";

  var grid = document.getElementById("grid");
  var filtersEl = document.getElementById("filters");
  var countEl = document.getElementById("project-count");

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  function pad2(n) {
    return n < 10 ? "0" + n : String(n);
  }

  function buildCard(p) {
    var card = el("article", "card");
    card.setAttribute("data-group", p.group);
    card.setAttribute("data-slug", p.slug);

    var top = el("div", "card-top");
    top.appendChild(el("span", "card-num", pad2(p.n)));
    top.appendChild(el("span", "card-group", p.groupLabel));
    card.appendChild(top);

    var h3 = el("h3", "card-title", p.title);
    h3.appendChild(el("span", "card-sub", "— " + p.subtitle));
    card.appendChild(h3);

    card.appendChild(el("p", "card-person", "대상: " + p.person));
    card.appendChild(el("p", "card-hook", p.hook));

    var dl = el("dl", "card-stats");
    p.stats.forEach(function (s) {
      var row = el("div", "stat");
      row.appendChild(el("dt", null, s.label));
      row.appendChild(el("dd", null, s.value));
      dl.appendChild(row);
    });
    card.appendChild(dl);

    card.appendChild(el("p", "card-basis", "가상 시나리오 실측 · 시간 모델 — " + p.scenario));

    var actions = el("div", "card-actions");
    var live = el("a", "btn-primary", "라이브 열기");
    live.href = p.live;
    live.target = "_blank";
    live.rel = "noopener";
    live.setAttribute("aria-label", p.title + " 라이브 열기(새 창)");
    actions.appendChild(live);

    var repo = el("a", "btn-ghost", "저장소");
    repo.href = p.repo;
    repo.target = "_blank";
    repo.rel = "noopener";
    repo.setAttribute("aria-label", p.title + " 저장소(새 창)");
    actions.appendChild(repo);
    card.appendChild(actions);

    return card;
  }

  function applyFilter(group) {
    var cards = grid.querySelectorAll(".card");
    var shown = 0;
    cards.forEach(function (card) {
      var match = group === "all" || card.getAttribute("data-group") === group;
      card.hidden = !match;
      if (match) shown += 1;
    });
    countEl.textContent = "10개 중 " + shown + "개";
  }

  function buildFilters(groups) {
    groups.forEach(function (g) {
      var btn = el("button", "filter-chip", g.label);
      btn.type = "button";
      btn.setAttribute("data-group", g.id);
      btn.setAttribute("aria-pressed", g.id === "all" ? "true" : "false");
      btn.addEventListener("click", function () {
        filtersEl.querySelectorAll(".filter-chip").forEach(function (b) {
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        applyFilter(g.id);
      });
      filtersEl.appendChild(btn);
    });
  }

  function showError() {
    grid.textContent = "";
    var note = el("p", "noscript-note", "프로젝트 목록을 불러오지 못했습니다. data/projects.json 파일을 확인해 주세요.");
    grid.appendChild(note);
  }

  fetch("data/projects.json")
    .then(function (res) {
      if (!res.ok) throw new Error("HTTP " + res.status);
      return res.json();
    })
    .then(function (data) {
      buildFilters(data.groups);
      grid.textContent = "";
      data.projects.forEach(function (p) {
        grid.appendChild(buildCard(p));
      });
      applyFilter("all");
    })
    .catch(showError);
})();
