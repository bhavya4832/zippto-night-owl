// Draws the "Night departures" board. All numbers come from Python (payload.py).

const CITY_ROW = () => (window.innerWidth <= 980 ? 108 : 72);

// ---------- icons: line drawings in the style of Lucide (lucide.dev, ISC licence) ----------
const ICONS = {
  ticket: '<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M13 5v2M13 17v2M13 11v2"/>',
  repeat: '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
  rupee: '<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3M9 13c6.667 0 6.667-10 0-10"/>',
  search: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
  play: '<path d="M6 3l14 9-14 9Z"/>',
  moon: '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
  pin: '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
  basket: '<path d="m5 11 4-7M19 11l-4-7M2 11h20M3.5 11l1.6 7.4a2 2 0 0 0 2 1.6h9.8a2 2 0 0 0 2-1.6l1.7-7.4M4.5 15.5h15"/>',
  bike: '<circle cx="18.5" cy="17.5" r="3.5"/><circle cx="5.5" cy="17.5" r="3.5"/><circle cx="15" cy="5" r="1"/><path d="M12 17.5V14l-3-3 4-3 2 3h2"/>',
  box: '<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73Z"/><path d="M12 22V12M3.3 7l8.7 5 8.7-5"/>',
  clock: '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
  check: '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
  pause: '<rect x="14" y="4" width="4" height="16" rx="1"/><rect x="6" y="4" width="4" height="16" rx="1"/>',
  down: '<path d="m22 17-8.5-8.5-5 5L2 7"/><path d="M16 17h6v-6"/>',
  undo: '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
};
const icon = (name) => `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">${ICONS[name]}</svg>`;
const PART_ICONS = { "Goods margin": "basket", "Delivery fee": "rupee", "Rider": "bike", "Packaging": "box", "Store cost": "moon" };
const STATUS_ICONS = { Losing: "down", Earning: "check", Pilot: "check", Kept: "check", Paused: "pause" };

// ---------- a landmark for each city, drawn as a flat silhouette ----------
const SKYLINES = {
  // Bengaluru: the domed assembly building among garden trees.
  Bengaluru: '<circle cx="28" cy="52" r="15"/><circle cx="52" cy="56" r="11"/><path d="M26 60h4v10h-4zM50 62h4v8h-4z"/><path d="M80 70V46h140v24h-14V54h-8v16h-12V54h-8v16h-12V54h-8v16h-12V54h-8v16h-12V54h-8v16h-12V54h-8v16zM76 40h148v6H76zM122 40V28h56v12zM130 28q20-30 40 0zM148 14V4h4v10z"/><circle cx="248" cy="56" r="11"/><circle cx="272" cy="50" r="17"/><path d="M246 62h4v8h-4zM270 60h4v10h-4z"/>',
  // Mumbai: the arch by the sea, with waves.
  Mumbai: '<path d="M20 70V44h14v26zM40 70V30h18v40zM246 70V36h16v34zM268 70V48h14v22z"/><path d="M96 70V22h108v48h-34V50q0-20-20-20t-20 20v20zM90 16h120v6H90zM100 16V6h10v10zM190 16V6h10v10zM128 16q22-20 44 0z"/><path d="M0 66q12-8 24 0t24 0 24 0 24 0v4H0zM204 66q12-8 24 0t24 0 24 0 24 0v4h-96z"/>',
  // Gurugram: glass office towers and the metro line.
  Gurugram: '<path d="M34 70V34h26v36zM66 70V12l26 8v50zM98 70V42h22v28zM128 70V4h30v66zM166 70V26h24v44zM196 70V16l28-8v62zM232 70V40h30v30z"/><path d="M0 52h300v5H0z" opacity="0.7"/><path d="M14 56h4v14h-4zM282 56h4v14h-4z"/>',
  // Hyderabad: the four towers of the old city.
  Hyderabad: '<path d="M84 70V14h10v56zM112 70V24h8v46zM180 70V24h8v46zM206 70V14h10v56z"/><path d="M82 14q7-18 14 0zM204 14q7-18 14 0zM110 24q6-14 12 0zM178 24q6-14 12 0z"/><path d="M94 70V34h112v36h-36V56q0-16-20-16t-20 16v14zM94 28h112v3H94z"/><path d="M30 70V54h34v16zM236 70V50h34v20z"/>',
};

// The city chosen on the open page, or null for the general look.
function themeCity(root, ui) {
  if (ui.gate === "decide") return ui.city;
  if (ui.gate === "money") return ui.hourCity === "All cities" ? null : ui.hourCity;
  if (ui.gate === "explore") return root.data.filters.cities.length === 1 ? root.data.filters.cities[0] : null;
  return null; // Habit has no city choice
}

function applyTheme(root, ui) {
  const city = themeCity(root, ui);
  if ((root.dataset.theme || "") === (city || "")) return;
  root.dataset.theme = city || "";
  root.querySelectorAll(".skyline").forEach((el) => {
    el.innerHTML = city ? `<svg viewBox="0 0 300 70" preserveAspectRatio="xMidYMax meet">${SKYLINES[city]}</svg>` : "";
    el.title = city || "";
  });
}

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
    return `<div class="part"><span>${icon(PART_ICONS[name])}${name}</span>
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
      line.innerHTML = `<span class="city">${icon("pin")}${row.name}</span><span class="flaps m"></span>
        <span class="flaps t"></span><span class="flaps o hide-small"></span><button class="status"></button>`;
      list.appendChild(line);
    }
    line.style.transform = `translateY(${order.indexOf(row.name) * CITY_ROW()}px)`;
    line.classList.toggle("picked", ui.city === row.name);
    flap(line.querySelector(".m"), row.open ? rupees(row.margin) : "PAUSED");
    flap(line.querySelector(".t"), rupeesWhole(row.total));
    flap(line.querySelector(".o"), whole(row.orders));
    const status = line.querySelector(".status");
    status.innerHTML = icon(STATUS_ICONS[row.status]) + row.status;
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
    (city ? ` <button class="reset" data-action="all">${icon("undo")}Show all cities</button>` : `<p>Select a city on the board to see its pass.</p>`);
}

// ---------- Gate 2: the habit ----------
// position runs from 0 (week 1) to 7 (week 8). In between, the plane follows the straight line.
function placePlane(plane, weeks, position) {
  const from = Math.min(Math.floor(position), 6);
  const step = position - from;
  const y = (v) => 260 - v * 4.6;
  const startY = y(weeks[from].lift), endY = y(weeks[from + 1].lift);
  const tilt = Math.atan2(endY - startY, 100) * 180 / Math.PI;
  plane.style.transform = `translate(${60 + position * 100}px, ${startY + (endY - startY) * step}px) rotate(${tilt}deg)`;
}
function drawHabit(root, data, ui) {
  const weeks = data.experiment.weeks;
  const week = weeks[ui.week - 1];
  root.querySelector("#week-name").textContent = `Week ${ui.week} of 8`;
  flap(root.querySelector("#lift"), `${week.lift > 0 ? "+" : ""}${week.lift.toFixed(0)}%`);
  root.querySelector("#lift-note").textContent =
    `Night orders with free delivery against control: ${week.free.toFixed(3)} and ${week.control.toFixed(3)} per user. ` +
    (week.low > 0 ? "The lift is clear this week." : "This week the lift could be zero.");
  const x = (i) => 60 + i * 100;
  const y = (v) => 260 - v * 4.6;
  const path = root.querySelector("#path");
  if (!path.children.length) {
    const band = weeks.map((w, i) => `${x(i)},${y(w.high)}`).concat(weeks.map((w, i) => `${x(i)},${y(w.low)}`).reverse());
    path.innerHTML = `<svg viewBox="0 0 800 320" role="img" aria-label="Lift in night orders falls from 37% in week 1 to 0% in week 8">
      ${[0, 20, 40].map((v) => `<line x1="50" x2="770" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)" stroke-width="${v ? 1 : 3}"/><text x="4" y="${y(v) + 5}">${v}%</text>`).join("")}
      <polygon points="${band.join(" ")}" fill="var(--series)" opacity="0.14"/>
      <polyline points="${weeks.map((w, i) => `${x(i)},${y(w.lift)}`).join(" ")}" fill="none" stroke="var(--series)" stroke-width="5" stroke-linejoin="round"/>
      ${weeks.map((w, i) => `<circle cx="${x(i)}" cy="${y(w.lift)}" r="6" fill="var(--paper)" stroke="var(--series)" stroke-width="3"/><text x="${x(i)}" y="312" text-anchor="middle">Wk ${i + 1}</text>`).join("")}
      <g class="plane" tabindex="0" role="slider" aria-label="Week since launch" aria-valuemin="1" aria-valuemax="8"><circle r="46" fill="transparent"/><circle class="ring" r="24" fill="var(--yellow)"/><path fill="#2d2542" d="M16 0 4-3-3-14h-5l4 11-8 1-4-5h-4l3 10-3 10h4l4-5 8 1-4 11h5l7-11z"/></g>
      <text class="now" x="400" y="28" text-anchor="middle">Lift in night orders, with 95% range</text></svg>`;
  }
  // The plane sits on the chosen week and tilts along the line.
  // While it is being dragged, the pointer places it instead (see movePlane).
  const plane = path.querySelector(".plane");
  if (!ui.dragging) placePlane(plane, weeks, ui.week - 1);
  plane.setAttribute("aria-valuenow", ui.week);
  plane.setAttribute("aria-valuetext", `Week ${ui.week}, lift ${week.lift.toFixed(0)}%`);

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
// The chosen hour paints the page background: the sun crosses it from 06:00 to 18:00, the moon the rest of the time.
function paintSky(root, hour) {
  const daytime = hour >= 6 && hour < 18;
  const way = ((hour + (daytime ? -6 : 6)) % 24) / 12; // 0 = rising, 1 = setting
  const back = root.querySelector(".backdrop");
  const lowSun = daytime && (hour < 9 || hour >= 16);
  back.style.setProperty("--hour-sky", !daytime ? "rgba(122, 104, 196, 0.24)" : lowSun ? "rgba(255, 140, 90, 0.26)" : "rgba(255, 200, 70, 0.26)");
  back.classList.toggle("moonlit", !daytime);
  const orbit = back.querySelector(".orbit");
  orbit.innerHTML = icon(daytime ? "sun" : "moon");
  // It stays on the right half, so it never sits behind the words.
  orbit.style.left = `${62 + way * 30}%`;
  orbit.style.top = `${150 - Math.sin(way * Math.PI) * 130}px`;
}

function drawClock(root, data, ui) {
  const rows = data.hours[ui.hourCity];
  const row = rows.find((h) => h.hour === ui.hour);
  const name = `${String(ui.hour).padStart(2, "0")}:00`;
  paintSky(root, ui.hour);
  flap(root.querySelector("#clock-hour"), name);
  flap(root.querySelector("#clock-margin"), row ? rupees(row.margin) : "CLOSED");
  root.querySelector("#clock-margin").classList.toggle("loss", !!row && row.margin < 0);
  root.querySelector("#hour-read").textContent = row
    ? `${row.margin < 0 ? "Each order loses" : "Each order earns"} this much at ${name} (${ui.hourCity}, ${whole(row.orders)} orders).`
    : `No orders at ${name} in ${ui.hourCity}.`;
  root.querySelectorAll(".hour").forEach((c) => c.classList.toggle("now", Number(c.dataset.hour) === ui.hour));
}

// The break-even lab: the same margin formula, with three numbers you can change.
// null in ui.lab means "leave it as it is today".
function labFigures(data, ui) {
  const city = data.cities.find((c) => c.name === ui.hourCity);
  const today = city ? city.parts : data.night.parts;
  const fee = ui.lab.fee ?? today["Delivery fee"];
  const rider = ui.lab.rider ?? -today["Rider"];
  const store = ui.lab.store ?? 2300;
  const parts = {
    "Goods margin": today["Goods margin"], "Delivery fee": fee, "Rider": -rider,
    "Packaging": today["Packaging"], "Store cost": today["Store cost"] * (store / 2300),
  };
  const margin = Object.values(parts).reduce((sum, v) => sum + v, 0);
  const orders = city ? city.today_orders : data.cities.reduce((sum, c) => sum + c.today_orders, 0);
  return { fee, rider, store, parts, margin, orders };
}

function drawLab(root, data, ui) {
  const lab = labFigures(data, ui);
  root.querySelector("#lab-city").textContent = `${ui.hourCity}, night orders. Drag a number and watch the result.`;
  ["fee", "rider", "store"].forEach((key) => {
    root.querySelector(`[data-lab="${key}"]`).value = lab[key];
    root.querySelector(`[data-shows="${key}"]`).textContent = key === "store" ? rupeesWhole(lab[key]) : rupees(lab[key]);
  });
  const margin = Math.abs(lab.margin) < 0.005 ? 0 : lab.margin; // avoid showing "−₹0.00"
  const output = root.querySelector("#lab-margin");
  flap(output, rupees(margin));
  output.classList.toggle("loss", margin < 0);
  // The gauge runs from −₹80 to +₹80, with zero in the middle.
  root.querySelector("#lab-marker").style.left = `${50 + Math.max(-80, Math.min(80, margin)) / 1.6}%`;
  const total = money(margin * lab.orders);
  const needed = lab.fee - lab.margin;
  root.querySelector("#lab-say").textContent = `${total} over eight weeks on ${whole(lab.orders)} orders. ` +
    (needed > 0 ? `Break-even fee: ${rupees(needed)}.` : "It breaks even with free delivery.");
  root.querySelector("#lab-parts").innerHTML = partRows(lab.parts);
}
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
  [...table.children].forEach((c) => c.querySelector(".up i").style.height = c.querySelector(".down i").style.height = "0px");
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
  drawClock(root, data, ui);
  drawLab(root, data, ui);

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
  const series = [["night", "var(--series)"], ["day", "#e0940a"]].map(([band, colour]) => {
    const rows = explore.weekly.filter((r) => r.hour_band === band);
    const points = rows.map((r) => [x(weeks.indexOf(r.week_start)), y(r[key]), r]);
    return `<polyline points="${points.map((p) => `${p[0]},${p[1]}`).join(" ")}" fill="none" stroke="${colour}" stroke-width="3"/>` +
      points.map((p) => `<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="${colour}"><title>${dayName(p[2].week_start)}, ${band}: ${format(p[2][key])}</title></circle>`).join("");
  }).join("");
  const step = Math.ceil(weeks.length / 8);
  return `<svg viewBox="0 0 600 240" role="img">
    ${[top, 0, bottom].filter((v, i, a) => a.indexOf(v) === i).map((v) => `<line x1="60" x2="590" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)"/><text x="54" y="${y(v) + 4}" text-anchor="end">${key === "orders" ? whole(v) : rupeesWhole(v)}</text>`).join("")}
    ${series}${weeks.map((w, i) => (i % step ? "" : `<text x="${x(i)}" y="232" text-anchor="middle">${dayName(w)}</text>`)).join("")}</svg>
    <p class="key">${[["night", "Night", "var(--series)"], ["day", "Day", "#e0940a"]].filter(([band]) => explore.weekly.some((r) => r.hour_band === band))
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
    `<button class="reset" data-action="reset">${icon("undo")}Reset filters</button>`;

  const box = root.querySelector("#explore");
  if (e.empty) {
    box.innerHTML = `<div class="empty">No orders match these filters. Change one, or press Reset filters.</div>`;
    return;
  }
  const measures = [["Orders", "orders", whole], ["GMV", "gmv", money], ["Net GMV, after refunds", "net_gmv", money],
    ["Average order value", "aov", rupees], ["Margin per order", "margin_per_order", rupees],
    ["Repeat rate (2+ orders)", "repeat_rate_pct", (v) => `${v.toFixed(2)}%`], ["On-time", "on_time_pct", (v) => `${v.toFixed(2)}%`]];
  const KPI_ICONS = ["basket", "rupee", "undo", "ticket", "rupee", "repeat", "clock"];
  if (!box.querySelector(".kpi-strip")) {
    box.innerHTML = `<div class="kpi-strip">${measures.map(([label], n) => `<div class="kpi"><p>${icon(KPI_ICONS[n])} ${label}</p><span class="flaps"></span><small></small><small></small></div>`).join("")}</div><div class="explore-grid"></div>`;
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
    gate: "decide", plan: "today", city: null, week: 1, hourCity: "All cities", hour: 2, lab: { fee: null, rider: null, store: null }, night: false, timer: null,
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
    root.dataset.gate = ui.gate;
    const owl = root.querySelector(".owl");
    owl.setAttribute("aria-label", ui.night ? "The owl is awake. Switch to day view" : "The owl is asleep. Switch to night view");
    owl.querySelector(".owl-hint").textContent = ui.night ? "Press the owl for day view" : "Press the owl for night view";
    owl.title = ui.night ? "Hoot. Press for day view" : "Shh. Press to wake the owl (night view)";
    if (ui.gate === "decide") { flap(root.querySelector("#headline"), "CHARGE ₹25 AT NIGHT"); drawDecision(root, root.data, ui); }
    if (ui.gate === "habit") drawHabit(root, root.data, ui);
    if (ui.gate === "money") drawMoney(root, root.data, ui);
    if (ui.gate === "explore") drawExplore(root, root.data);
    applyTheme(root, ui);
  }

  // Day to night: the new colours spread out from the owl.
  if (!document.getElementById("board-sky")) {
    const style = document.createElement("style");
    style.id = "board-sky"; // the browser's page-change effect is styled on the document, not inside the board
    style.textContent = "::view-transition-old(root), ::view-transition-new(root) { animation: none; mix-blend-mode: normal; }";
    document.head.appendChild(style);
  }
  function switchSky() {
    const change = () => { ui.night = !ui.night; showGate(); };
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return change();
    if (!document.startViewTransition) return change(); // older browsers switch at once
    const box = root.querySelector(".owl svg").getBoundingClientRect();
    const x = box.left + box.width / 2, y = box.top + box.height / 2;
    const far = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    const transition = document.startViewTransition(change);
    transition.ready.then(() => document.documentElement.animate(
      { clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${far}px at ${x}px ${y}px)`] },
      { duration: 1100, easing: "cubic-bezier(0.45, 0, 0.25, 1)", pseudoElement: "::view-transition-new(root)" },
    )).catch(() => {}); // the browser skips the effect if the tab is hidden
  }

  const send = (changes) => setStateValue("filters", { ...root.data.filters, ...changes });
  const stop = () => { clearInterval(ui.timer); ui.timer = null; };

  root.onclick = (event) => {
    const hit = (selector) => event.target.closest(selector);
    let el;
    if ((el = hit("button[data-gate]"))) { stop(); ui.gate = el.dataset.gate; showGate(); }
    else if (hit("[data-action='sky']")) switchSky();
    else if (hit("[data-action='day']")) {
      stop();
      ui.hour = 0; drawClock(root, root.data, ui);
      ui.timer = setInterval(() => { if (ui.hour >= 23) return stop(); ui.hour += 1; drawClock(root, root.data, ui); }, 500);
    }
    else if (hit("[data-action='even']")) {
      const lab = labFigures(root.data, ui);
      ui.lab.fee = Math.max(0, lab.fee - lab.margin);
      drawLab(root, root.data, ui);
    }
    else if (hit("[data-action='today']")) { ui.lab = { fee: null, rider: null, store: null }; drawLab(root, root.data, ui); }
    else if ((el = hit(".hour"))) { stop(); ui.hour = Number(el.dataset.hour); drawClock(root, root.data, ui); }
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
    applyTheme(root, ui); // a city may just have been chosen
  };
  root.onkeydown = (event) => {
    // Arrow keys move the plane, for people who do not use a mouse.
    if (event.target.classList.contains("plane")) {
      const moves = { ArrowLeft: ui.week - 1, ArrowDown: ui.week - 1, ArrowRight: ui.week + 1, ArrowUp: ui.week + 1, Home: 1, End: 8 };
      if (event.key in moves) { event.preventDefault(); goToWeek(moves[event.key]); }
    }
    if ((event.key === "Enter" || event.key === " ") && event.target.classList.contains("flight")) {
      event.preventDefault();
      event.target.click();
    }
  };
  root.onchange = (event) => {
    if (event.target.dataset.week) send({ [event.target.dataset.week]: event.target.value });
  };
  const goToWeek = (week) => { stop(); ui.week = Math.min(8, Math.max(1, week)); drawHabit(root, root.data, ui); };

  // Turn the pointer's screen position into a place on the chart (0 to 7).
  const movePlane = (event) => {
    const chart = root.querySelector("#path svg");
    const point = new DOMPoint(event.clientX, event.clientY).matrixTransform(chart.getScreenCTM().inverse());
    const position = Math.min(7, Math.max(0, (point.x - 60) / 100));
    goToWeek(Math.round(position) + 1);
    placePlane(chart.querySelector(".plane"), root.data.experiment.weeks, position);
  };
  root.onpointerdown = (event) => {
    const plane = event.target.closest(".plane");
    if (!plane) return;
    event.preventDefault();
    plane.setPointerCapture(event.pointerId); // keep receiving moves even off the plane
    ui.dragging = true;
    plane.classList.add("dragging");
    stop();
  };
  // Letting go drops the plane onto the nearest week.
  root.onpointerup = root.onpointercancel = () => {
    if (!ui.dragging) return;
    ui.dragging = false;
    root.querySelector(".plane").classList.remove("dragging");
    drawHabit(root, root.data, ui);
  };

  // Pointing at (or tabbing to) a column moves the clock to that hour.
  const readHour = (event) => {
    const column = event.target.closest(".hour");
    if (!column || ui.timer) return;
    ui.hour = Number(column.dataset.hour);
    drawClock(root, root.data, ui);
  };
  root.onmouseover = readHour;
  root.oninput = (event) => {
    const key = event.target.dataset.lab;
    if (!key) return;
    ui.lab[key] = Number(event.target.value);
    drawLab(root, root.data, ui);
  };
  // The awake owl watches the pointer: each pupil moves a little towards it.
  root.onpointermove = (event) => {
    if (ui.dragging) movePlane(event);
    if (!ui.night) return;
    const box = root.querySelector(".owl").getBoundingClientRect();
    const x = event.clientX - (box.left + box.width / 2);
    const y = event.clientY - (box.top + box.height / 2);
    const far = Math.max(Math.hypot(x, y), 1);
    const reach = Math.min(far / 40, 7);
    root.querySelectorAll(".pupil").forEach((p) => (p.style.transform = `translate(${(x / far) * reach}px, ${(y / far) * reach}px)`));
  };
  root.onfocusin = readHour;

  root.querySelectorAll("[data-icon]").forEach((el) => (el.outerHTML = icon(el.dataset.icon)));
  showGate();
}
