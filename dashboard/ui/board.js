// Draws the "Night departures" board. All numbers come from Python (payload.py).

const CITY_ROW = () => (window.innerWidth <= 980 ? 108 : 72);

// ---------- number formats (Indian commas) ----------
const whole = (v) => Math.round(v).toLocaleString("en-IN");
const sign = (v) => (v < 0 ? "−" : "");
const rupees = (v) => `${sign(v)}₹${Math.abs(v).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
const rupeesWhole = (v) => `${sign(Math.round(v))}₹${whole(Math.abs(v))}`;
const money = (v) => {
  if (Math.abs(v) >= 1e7) return `${sign(v)}₹${(Math.abs(v) / 1e7).toFixed(2)} Cr`;
  if (Math.abs(v) >= 1e5) return `${sign(v)}₹${(Math.abs(v) / 1e5).toFixed(2)} L`;
  return rupeesWhole(v);
};
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const dayName = (iso) => `${iso.slice(8, 10)} ${MONTHS[Number(iso.slice(5, 7)) - 1]}`;

// ---------- split-flap text: only the letters that change will turn ----------
function flap(element, text) {
  const old = element.dataset.text || "";
  if (old === text) return;
  element.dataset.text = text;
  element.setAttribute("aria-label", text);
  // Letters are grouped by word, so a long line never breaks in the middle of a word.
  let i = 0;
  element.innerHTML = text.split(" ").map((word) => {
    const cells = [...word].map((letter) => {
      const turn = old[i] !== letter ? "turn" : "";
      return `<i aria-hidden="true" class="${turn}" style="animation-delay:${i++ * 28}ms">${letter}</i>`;
    }).join("");
    i++; // the space between words
    return `<b>${cells}</b>`;
  }).join("");
}

// ---------- one boarding pass with a margin build-up ----------
function partRows(parts) {
  const rows = Object.entries(parts).filter(([name]) => name !== "Margin");
  return rows.map(([name, value]) => {
    // The middle of the track is zero. Money in goes right, costs go left.
    const width = Math.min(Math.abs(value) / 130, 1) * 50;
    const left = value < 0 ? 50 - width : 50;
    const colour = value < 0 ? "var(--red)" : "var(--green)";
    const text = Math.abs(value) < 0.5 ? "0" : `${value > 0 ? "+" : "−"}${Math.abs(value).toFixed(0)}`;
    return `<div class="part"><span>${name}</span>
      <span class="track"><i style="left:${left}%;width:${width}%;background:${colour}"></i></span><em>${text}</em></div>`;
  }).join("");
}

// ---------- Gate 1: the decision ----------
function drawDecision(root, data, ui) {
  const plan = ui.plan === "plan";
  const rows = data.cities.map((city) => {
    const open = !plan || ui.kept.has(city.name);
    const margin = plan ? city.plan_margin_per_order : city.today_margin_per_order;
    const total = !open ? 0 : plan ? city.plan_total : city.today_total;
    const orders = !open ? 0 : plan ? city.plan_orders : city.today_orders;
    // "Pilot" is only for the two recommended cities. Another city you switch on is just "Kept".
    const kept = ["Bengaluru", "Mumbai"].includes(city.name) ? "Pilot" : "Kept";
    const status = !plan ? (margin < 0 ? "Losing" : "Earning") : open ? kept : "Paused";
    return { ...city, open, margin, total, orders, status };
  });
  // The best margin per order sits at the top; paused cities go to the bottom.
  const order = [...rows].sort((a, b) => b.open - a.open || b.margin - a.margin).map((r) => r.name);

  const list = root.querySelector("#flights");
  rows.forEach((row) => {
    let line = list.querySelector(`[data-city="${row.name}"]`);
    if (!line) {
      line = document.createElement("div");
      line.className = "flight";
      line.dataset.city = row.name;
      line.tabIndex = 0;
      line.setAttribute("role", "button");
      line.innerHTML = `<span class="city">${row.name}</span><span class="flaps m"></span>
        <span class="flaps t"></span><span class="flaps o hide-small"></span><button class="status"></button>`;
      list.appendChild(line);
    }
    line.style.transform = `translateY(${order.indexOf(row.name) * CITY_ROW()}px)`;
    line.classList.toggle("picked", ui.city === row.name);
    flap(line.querySelector(".m"), row.open ? rupees(row.margin) : "PAUSED");
    flap(line.querySelector(".t"), rupeesWhole(row.total));
    flap(line.querySelector(".o"), whole(row.orders));
    const status = line.querySelector(".status");
    status.textContent = row.status;
    status.className = `status ${row.status.toLowerCase()}`;
    root.querySelector("#hint").textContent = plan ? "Press a status to keep or pause that city." : "Press a city to see its boarding pass.";
    status.title = plan ? `${row.open ? "Pause" : "Keep"} night delivery in ${row.name}` : "Switch to the ₹25 plan to change status";
  });

  const today = data.cities.reduce((sum, c) => sum + c.today_total, 0);
  const planTotal = data.cities.filter((c) => ui.kept.has(c.name)).reduce((sum, c) => sum + c.plan_total, 0);
  const totals = root.querySelector("#totals");
  if (!totals.children.length) {
    totals.innerHTML = ["Total today", "Total under the plan", "Change"]
      .map((label) => `<div><p>${label}</p><span class="flaps"></span></div>`).join("");
  }
  const change = planTotal - today;
  [rupeesWhole(today), rupeesWhole(planTotal), (change > 0 ? "+" : "") + rupeesWhole(change)]
    .forEach((text, i) => flap(totals.querySelectorAll(".flaps")[i], text));
  root.querySelectorAll("[data-plan]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.plan === ui.plan));
  drawPass(root, data, ui);
}

function drawPass(root, data, ui) {
  const city = data.cities.find((c) => c.name === ui.city);
  const plan = ui.plan === "plan";
  const parts = city ? city.parts : data.night.parts;
  let margin = city ? city.today_margin_per_order : data.night.margin;
  if (plan && city) margin = city.plan_margin_per_order;
  if (plan && !city) {
    const kept = data.cities.filter((c) => ui.kept.has(c.name));
    const orders = kept.reduce((sum, c) => sum + c.plan_orders, 0);
    margin = orders ? kept.reduce((sum, c) => sum + c.plan_total, 0) / orders : 0;
  }
  const pass = root.querySelector("#pass");
  if (!pass.children.length) {
    pass.innerHTML = `<div class="pass-head"><span>Boarding pass</span><span>One night order</span></div>
      <div class="pass-body"><div class="route"></div><p></p><div class="lines"></div></div>
      <div class="stub"><span class="flaps"></span><p></p><div class="extra"></div><div class="barcode" aria-hidden="true"></div></div>`;
  }
  const paused = plan && city && !ui.kept.has(city.name);
  pass.querySelector(".route").textContent = city ? city.name : plan ? "Kept cities" : "All four cities";
  pass.querySelector(".pass-body p").textContent = plan ? "Today's build-up, for reference (rupees)" : "Money in and out today (rupees)";
  pass.querySelector(".lines").innerHTML = partRows(parts);
  flap(pass.querySelector(".stub .flaps"), paused ? "PAUSED" : rupees(margin));
  pass.querySelector(".stub p").textContent = paused ? "No night orders here under this plan."
    : plan ? "Estimated margin per order at ₹25." : "Margin per night order today.";
  pass.querySelector(".extra").innerHTML =
    (plan ? `<span class="stamp">ESTIMATE, NOT A TEST</span>` : "") +
    (city ? ` <button class="reset" data-action="all">Show all cities</button>` : `<p>Select a city on the board to see its pass.</p>`);
}

// ---------- Gate 2: the habit ----------
function drawHabit(root, data, ui) {
  const weeks = data.experiment.weeks;
  const week = weeks[ui.week - 1];
  root.querySelector("#week-name").textContent = `Week ${ui.week} of 8`;
  flap(root.querySelector("#lift"), `${week.lift > 0 ? "+" : ""}${week.lift.toFixed(0)}%`);
  root.querySelector("#lift-note").textContent =
    `Night orders with free delivery against control: ${week.free.toFixed(3)} and ${week.control.toFixed(3)} per user. ` +
    (week.low > 0 ? "The lift is clear this week." : "This week the lift could be zero.");
  root.querySelector("#week").value = ui.week;

  const x = (i) => 60 + i * 100;
  const y = (v) => 260 - v * 4.6;
  const path = root.querySelector("#path");
  if (!path.children.length) {
    const band = weeks.map((w, i) => `${x(i)},${y(w.high)}`).concat(weeks.map((w, i) => `${x(i)},${y(w.low)}`).reverse());
    path.innerHTML = `<svg viewBox="0 0 800 320" role="img" aria-label="Lift in night orders falls from 37% in week 1 to 0% in week 8">
      ${[0, 20, 40].map((v) => `<line x1="50" x2="770" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)" stroke-width="${v ? 1 : 3}"/><text x="4" y="${y(v) + 5}">${v}%</text>`).join("")}
      <polygon points="${band.join(" ")}" fill="var(--cobalt)" opacity="0.14"/>
      <polyline points="${weeks.map((w, i) => `${x(i)},${y(w.lift)}`).join(" ")}" fill="none" stroke="var(--cobalt)" stroke-width="5" stroke-linejoin="round"/>
      ${weeks.map((w, i) => `<circle cx="${x(i)}" cy="${y(w.lift)}" r="6" fill="var(--paper)" stroke="var(--cobalt)" stroke-width="3"/><text x="${x(i)}" y="312" text-anchor="middle">Wk ${i + 1}</text>`).join("")}
      <g class="plane"><circle r="24" fill="var(--yellow)"/><path fill="#0c1633" d="M16 0 4-3-3-14h-5l4 11-8 1-4-5h-4l3 10-3 10h4l4-5 8 1-4 11h5l7-11z"/></g>
      <text class="now" x="400" y="20" text-anchor="middle">Lift in night orders, with 95% range</text></svg>`;
  }
  // The plane sits on the chosen week and tilts along the line.
  const next = weeks[Math.min(ui.week, 7)];
  const tilt = Math.atan2(y(next.lift) - y(week.lift), 100) * 180 / Math.PI;
  path.querySelector(".plane").style.transform = `translate(${x(ui.week - 1)}px, ${y(week.lift)}px) rotate(${tilt}deg)`;

  // On a narrow screen the chart scrolls sideways, so it follows the plane.
  path.scrollLeft = (x(ui.week - 1) / 800) * path.scrollWidth - path.clientWidth / 2;

  const groups = root.querySelector("#groups");
  if (!groups.children.length) {
    groups.innerHTML = [["Free delivery", data.experiment.free], ["Control", data.experiment.control]].map(([name, g]) => `
      <article class="pass"><div class="pass-head"><span>${name}</span><span>Night fee ₹${g.fee}</span></div>
      <div class="pass-body"><div class="stats">
        <div class="stat"><p>Night orders per user</p><b>${g.night_orders_per_user.toFixed(3)}</b></div>
        <div class="stat"><p>Night margin per user, before store cost</p><b>${rupees(g.night_margin_per_user)}</b></div>
        <div class="stat"><p>Total margin per user, before store cost</p><b>${rupees(g.total_margin_per_user)}</b></div>
      </div></div></article>`).join("");
  }
}

// ---------- Gate 3: the money ----------
function drawMoney(root, data, ui) {
  const names = Object.keys(data.hours);
  root.querySelector("#hour-cities").innerHTML = names.map((n) =>
    `<button data-hours="${n}" aria-pressed="${n === ui.hourCity}">${n}</button>`).join("");
  const table = root.querySelector("#hours");
  if (!table.children.length) {
    table.innerHTML = Array.from({ length: 24 }, (_, h) => `<div class="hour ${h < 4 ? "dark" : ""}" data-hour="${h}" tabindex="0">
      <div class="up"><i style="height:0"></i></div><div class="down"><i style="height:0"></i></div><small>${String(h).padStart(2, "0")}</small></div>`).join("");
  }
  // One scale for every city, so switching city shows a true change.
  const all = Object.values(data.hours).flat().map((h) => h.margin);
  const scale = Math.max(...all.map(Math.abs));
  const compact = window.innerWidth <= 980;
  data.hours[ui.hourCity].forEach((h) => {
    const column = table.children[h.hour];
    column.querySelector(".up i").style.height = `${h.margin > 0 ? (h.margin / scale) * (compact ? 104 : 180) : 0}px`;
    column.querySelector(".down i").style.height = `${h.margin < 0 ? (-h.margin / scale) * (compact ? 76 : 110) : 0}px`;
    column.dataset.say = `${String(h.hour).padStart(2, "0")}:00 in ${ui.hourCity}: ${rupees(h.margin)} per order, ${whole(h.orders)} orders.`;
    column.setAttribute("aria-label", column.dataset.say);
  });
  // Hours with no orders at all are labelled, so a blank column does not look like zero margin.
  const used = new Set(data.hours[ui.hourCity].map((h) => h.hour));
  [...table.children].forEach((column, hour) => {
    column.classList.toggle("none", !used.has(hour));
    if (!used.has(hour)) column.dataset.say = `${String(hour).padStart(2, "0")}:00 in ${ui.hourCity}: no orders.`;
  });
  root.querySelector("#hour-read").textContent = "Point at an hour to read it. Shaded hours are the night window.";

  root.querySelector("#buildups").innerHTML = [["Night", data.night], ["Day", data.day]].map(([name, side]) => `
    <article class="pass"><div class="pass-head"><span>${name} order, all cities</span><span>Margin ${rupees(side.margin)}</span></div>
    <div class="pass-body">${partRows(side.parts)}</div></article>`).join("");
}

// ---------- Gate 4: explore ----------
function chips(label, key, options, chosen) {
  return `<div class="field"><p>${label}</p><div class="chips" role="group" aria-label="${label}">${options.map(([value, text]) =>
    `<button data-filter="${key}" data-value="${value}" aria-pressed="${chosen.includes(value)}">${text}</button>`).join("")}</div></div>`;
}

function weeklyChart(explore, key, format) {
  const weeks = [...new Set(explore.weekly.map((r) => r.week_start))].sort();
  const values = explore.weekly.map((r) => r[key]);
  const top = Math.max(...values, 0), bottom = Math.min(...values, 0);
  const x = (i) => 64 + (i + 0.5) * (520 / weeks.length);
  const y = (v) => 20 + (top - v) / (top - bottom || 1) * 180;
  const series = [["night", "#4a78e0"], ["day", "#e0940a"]].map(([band, colour]) => {
    const rows = explore.weekly.filter((r) => r.hour_band === band);
    const points = rows.map((r) => [x(weeks.indexOf(r.week_start)), y(r[key]), r]);
    return `<polyline points="${points.map((p) => `${p[0]},${p[1]}`).join(" ")}" fill="none" stroke="${colour}" stroke-width="3"/>` +
      points.map((p) => `<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="${colour}"><title>${dayName(p[2].week_start)}, ${band}: ${format(p[2][key])}</title></circle>`).join("");
  }).join("");
  const step = Math.ceil(weeks.length / 8);
  return `<svg viewBox="0 0 600 240" role="img">
    ${[top, 0, bottom].filter((v, i, a) => a.indexOf(v) === i).map((v) => `<line x1="60" x2="590" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)"/><text x="54" y="${y(v) + 4}" text-anchor="end">${key === "orders" ? whole(v) : rupeesWhole(v)}</text>`).join("")}
    ${series}${weeks.map((w, i) => (i % step ? "" : `<text x="${x(i)}" y="232" text-anchor="middle">${dayName(w)}</text>`)).join("")}</svg>
    <p class="key">${[["night", "Night", "#4a78e0"], ["day", "Day", "#e0940a"]].filter(([band]) => explore.weekly.some((r) => r.hour_band === band))
      .map(([, name, colour]) => `<span><i style="background:${colour}"></i>${name}</span>`).join("")}</p>`;
}

function drawExplore(root, data) {
  const f = data.filters, e = data.explore;
  const weekOptions = (chosen) => e.weeks.map((w) => `<option value="${w}" ${w === chosen ? "selected" : ""}>${dayName(w)}</option>`).join("");
  root.querySelector("#filters").innerHTML =
    chips("City (none selected means all)", "cities", e.city_names.map((c) => [c, c]), f.cities) +
    chips("Night or day", "band", [["all", "All"], ["night", "Night"], ["day", "Day"]], [f.band]) +
    chips("Hour band (none means all)", "slots", ["Night (00-03)", "Morning (04-11)", "Afternoon (12-17)", "Evening (18-23)"].map((s) => [s, s]), f.slots) +
    chips("Experiment group (none means both)", "groups", [["control", "Control"], ["free_delivery", "Free delivery"]], f.groups) +
    `<div class="field"><p>Weeks starting</p><select data-week="from_week" aria-label="From week">${weekOptions(e.from_week)}</select>
      to <select data-week="to_week" aria-label="To week">${weekOptions(e.to_week)}</select></div>` +
    chips("Period", "since", [["true", "Since launch"], ["false", "All 16 weeks"]], [String(f.since)]) +
    `<button class="reset" data-action="reset">Reset filters</button>`;

  const box = root.querySelector("#explore");
  if (e.empty) {
    box.innerHTML = `<div class="empty">No orders match these filters. Change one, or press Reset filters.</div>`;
    return;
  }
  const measures = [["Orders", "orders", whole], ["GMV", "gmv", money], ["Net GMV, after refunds", "net_gmv", money],
    ["Average order value", "aov", rupees], ["Margin per order", "margin_per_order", rupees],
    ["Repeat rate (2+ orders)", "repeat_rate_pct", (v) => `${v.toFixed(2)}%`], ["On-time", "on_time_pct", (v) => `${v.toFixed(2)}%`]];
  if (!box.querySelector(".kpi-strip")) {
    box.innerHTML = `<div class="kpi-strip">${measures.map(([label]) => `<div class="kpi"><p>${label}</p><span class="flaps"></span><small></small><small></small></div>`).join("")}</div><div class="explore-grid"></div>`;
  }
  const both = e.kpis.night && e.kpis.day;
  box.querySelectorAll(".kpi").forEach((tile, i) => {
    const [, key, format] = measures[i];
    flap(tile.querySelector(".flaps"), format(e.kpis.all[key]));
    const lines = tile.querySelectorAll("small");
    lines[0].textContent = both ? `Night ${format(e.kpis.night[key])}` : "";
    lines[1].textContent = both ? `Day ${format(e.kpis.day[key])}` : "";
  });

  const d = e.drill;
  const level = d.store ? "Hour (IST)" : d.city ? "Store" : "City";
  const groups = e.groups.map((g) => `<tr><td>${g.experiment_group === "control" ? "Control" : "Free delivery"}</td><td>${whole(g.orders)}</td><td>${rupees(g.margin_per_order)}</td></tr>`).join("");
  box.querySelector(".explore-grid").innerHTML = `
    <div class="panel"><h3>Orders by week</h3>${weeklyChart(e, "orders", whole)}</div>
    <div class="panel"><h3>Margin per order by week</h3><p>Night store cost is averaged over the whole period, so weekly margins are approximate.</p>${weeklyChart(e, "margin_per_order", rupees)}</div>
    <div class="panel" style="grid-column:1/-1"><h3>Drill down: city, store, hour</h3><p>Press a city, then a store. Repeat rate is counted inside each row.</p>
      <div class="crumbs"><button data-drill="all">All cities</button>${d.city ? `<span>/</span><button data-drill="city">${d.city}</button>` : ""}${d.store ? `<span>/ ${d.store}</span>` : ""}</div>
      <div class="table-wrap"><table><thead><tr><th>${level}</th><th>Orders</th><th>GMV</th><th>Net GMV</th><th>AOV</th><th>Margin per order</th><th>On-time</th><th>Repeat rate</th></tr></thead>
      <tbody>${d.rows.map((r) => `<tr ${d.store ? "" : `data-open="${r.name}"`}><td>${d.store ? r.name.padStart(2, "0") : `<button>${r.name}</button>`}</td><td>${whole(r.orders)}</td><td>${money(r.gmv)}</td><td>${money(r.net_gmv)}</td>
        <td>${rupees(r.aov)}</td><td>${rupees(r.margin_per_order)}</td><td>${r.on_time_pct.toFixed(2)}%</td><td>${r.repeat_rate_pct.toFixed(2)}%</td></tr>`).join("")}</tbody></table></div></div>
    ${groups ? `<div class="panel" style="grid-column:1/-1"><h3>Night orders by experiment group</h3><p>Margin includes store cost. The per-user test is under Habit.</p>
      <div class="table-wrap"><table><thead><tr><th>Group</th><th>Night orders</th><th>Night margin per order</th></tr></thead><tbody>${groups}</tbody></table></div></div>` : ""}`;
}

// ---------- the component: Streamlit calls this every time the data changes ----------
export default function ({ data, parentElement, setStateValue }) {
  const root = parentElement.querySelector(".terminal");
  // "ui" remembers what is open on screen between Python runs.
  const ui = root.ui || (root.ui = {
    gate: "decide", plan: "today", city: null, week: 1, hourCity: "All cities", night: false, timer: null,
    kept: new Set(["Bengaluru", "Mumbai"]),
  });
  root.data = data;

  if (!document.getElementById("board-font")) {
    const link = document.createElement("link");
    link.id = "board-font";
    link.rel = "stylesheet";
    link.href = "https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@600;700;800&display=swap";
    document.head.appendChild(link);
  }

  function showGate() {
    root.querySelectorAll("[data-panel]").forEach((p) => p.classList.toggle("open", p.dataset.panel === ui.gate));
    root.querySelectorAll("[data-gate]").forEach((b) => b.setAttribute("aria-selected", b.dataset.gate === ui.gate));
    root.classList.toggle("night", ui.night);
    root.querySelector(".sky").textContent = ui.night ? "Day view" : "Night view";
    if (ui.gate === "decide") { flap(root.querySelector("#headline"), "CHARGE ₹25 AT NIGHT"); drawDecision(root, root.data, ui); }
    if (ui.gate === "habit") drawHabit(root, root.data, ui);
    if (ui.gate === "money") drawMoney(root, root.data, ui);
    if (ui.gate === "explore") drawExplore(root, root.data);
  }

  const send = (changes) => setStateValue("filters", { ...root.data.filters, ...changes });
  const stop = () => { clearInterval(ui.timer); ui.timer = null; };

  root.onclick = (event) => {
    const hit = (selector) => event.target.closest(selector);
    let el;
    if ((el = hit("[data-gate]"))) { stop(); ui.gate = el.dataset.gate; showGate(); }
    else if (hit("[data-action='sky']")) { ui.night = !ui.night; showGate(); }
    else if ((el = hit("[data-plan]"))) { ui.plan = el.dataset.plan; drawDecision(root, root.data, ui); }
    else if ((el = hit(".flight"))) {
      const city = el.dataset.city;
      // In the plan, the status button keeps or pauses a city. The rest of the row shows its pass.
      if (hit(".status") && ui.plan === "plan") { ui.kept.has(city) ? ui.kept.delete(city) : ui.kept.add(city); }
      ui.city = city;
      drawDecision(root, root.data, ui);
    }
    else if (hit("[data-action='all']")) { ui.city = null; drawDecision(root, root.data, ui); }
    else if (hit("[data-action='play']")) {
      stop();
      ui.week = 1; drawHabit(root, root.data, ui);
      ui.timer = setInterval(() => { if (ui.week >= 8) return stop(); ui.week += 1; drawHabit(root, root.data, ui); }, 900);
    }
    else if ((el = hit("[data-hours]"))) { ui.hourCity = el.dataset.hours; drawMoney(root, root.data, ui); }
    else if ((el = hit("[data-filter]"))) {
      const key = el.dataset.filter, value = el.dataset.value;
      if (key === "band") send({ band: value });
      else if (key === "since") send({ since: value === "true", from_week: null, to_week: null });
      else {
        const list = root.data.filters[key];
        send({ [key]: list.includes(value) ? list.filter((v) => v !== value) : [...list, value] });
      }
    }
    else if (hit("[data-action='reset']")) send({ since: true, cities: [], band: "all", slots: [], groups: [], from_week: null, to_week: null, drill_city: null, drill_store: null });
    else if ((el = hit("[data-drill]"))) send(el.dataset.drill === "all" ? { drill_city: null, drill_store: null } : { drill_store: null });
    else if ((el = hit("[data-open]"))) {
      send(root.data.explore.drill.city ? { drill_store: el.dataset.open } : { drill_city: el.dataset.open });
    }
  };
  root.onkeydown = (event) => {
    if ((event.key === "Enter" || event.key === " ") && event.target.classList.contains("flight")) {
      event.preventDefault();
      event.target.click();
    }
  };
  root.onchange = (event) => {
    if (event.target.dataset.week) send({ [event.target.dataset.week]: event.target.value });
  };
  root.oninput = (event) => {
    if (event.target.id === "week") { stop(); ui.week = Number(event.target.value); drawHabit(root, root.data, ui); }
  };
  const readHour = (event) => {
    const column = event.target.closest(".hour");
    if (column) root.querySelector("#hour-read").textContent = column.dataset.say;
  };
  root.onmouseover = readHour;
  root.onfocusin = readHour;

  showGate();
}
