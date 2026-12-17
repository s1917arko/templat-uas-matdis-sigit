// ======================================================
// SPA UAS Matematika Diskrit (Hard-coded sinkron Python)
// ======================================================

// ---- Navigasi Tab ----
const allTabBtns = document.querySelectorAll("[data-tab]");
const allPanels = document.querySelectorAll(".tab-panel");

function switchTab(tabId) {
  allPanels.forEach((p) => p.classList.toggle("active", p.id === `tab-${tabId}`));
  allTabBtns.forEach((b) => b.classList.toggle("active", b.dataset.tab === tabId));
  window.scrollTo({ top: 0, behavior: "smooth" });
}

allTabBtns.forEach((btn) => btn.addEventListener("click", () => switchTab(btn.dataset.tab)));
document.querySelectorAll("[data-goto]").forEach((el) =>
  el.addEventListener("click", () => switchTab(el.dataset.goto))
);

// ======================================================
// MODUL W2: GRAF & DIJKSTRA
// ======================================================
const NODE_POS_GUDANG = {
  A: { x: 75, y: 180 },
  B: { x: 210, y: 80 },
  C: { x: 210, y: 270 },
  D: { x: 370, y: 80 },
  E: { x: 370, y: 210 },
  F: { x: 430, y: 300 },
  G: { x: 560, y: 180 },
};

const NODE_POS_KAMPUS = {
  A: { x: 80, y: 180 },
  B: { x: 225, y: 90 },
  D: { x: 225, y: 275 },
  C: { x: 380, y: 65 },
  E: { x: 380, y: 185 },
  F: { x: 380, y: 300 },
  G: { x: 555, y: 230 },
};

const EDGES_GUDANG = [
  ["A", "B", 4], ["A", "C", 2], ["B", "C", 1], ["B", "D", 5],
  ["C", "E", 8], ["C", "F", 10], ["D", "E", 2], ["D", "G", 6],
  ["E", "F", 2], ["F", "G", 3],
];

const EDGES_KAMPUS = [
  ["A", "B", 7], ["A", "D", 5], ["B", "C", 8], ["B", "D", 10],
  ["B", "E", 6], ["C", "E", 4], ["D", "E", 14], ["D", "F", 9],
  ["E", "F", 11], ["E", "G", 12], ["F", "G", 13],
];

let currentDataset = "gudang";
let currentScenario = "normal";
let dijkStep = 0;
let dijkTimer = null;
let dijkData = null;

function getActiveEdges() {
  if (currentDataset === "kampus") return EDGES_KAMPUS;
  let edges = EDGES_GUDANG.map((e) => [...e]);
  if (currentScenario === "putus_bc") {
    edges = edges.filter(([a, b]) => !(a === "B" && b === "C"));
  } else if (currentScenario === "putus_bd") {
    edges = edges.filter(([a, b]) => !(a === "B" && b === "D"));
  } else if (currentScenario === "turun_fg") {
    edges = edges.map(([a, b, w]) => (a === "F" && b === "G" ? [a, b, 1] : [a, b, w]));
  }
  return edges;
}

function runDijkstraSteps(nodes, edges, source) {
  const adj = {};
  nodes.forEach((n) => (adj[n] = []));
  edges.forEach(([u, v, w]) => {
    adj[u].push({ to: v, w });
    adj[v].push({ to: u, w });
  });

  const dist = {};
  const prev = {};
  const visited = new Set();
  nodes.forEach((n) => {
    dist[n] = Infinity;
    prev[n] = null;
  });
  dist[source] = 0;

  const steps = [
    { iter: 0, chosen: "-", dist: { ...dist }, prev: { ...prev }, visited: new Set() },
  ];

  let iter = 0;
  while (visited.size < nodes.length) {
    let u = null;
    let minD = Infinity;
    for (const n of nodes) {
      if (!visited.has(n) && dist[n] < minD) {
        minD = dist[n];
        u = n;
      }
    }
    if (u === null) break;
    visited.add(u);
    iter += 1;

    for (const edge of adj[u]) {
      if (!visited.has(edge.to)) {
        const cand = dist[u] + edge.w;
        if (cand < dist[edge.to]) {
          dist[edge.to] = cand;
          prev[edge.to] = u;
        }
      }
    }

    steps.push({
      iter,
      chosen: u,
      dist: { ...dist },
      prev: { ...prev },
      visited: new Set(visited),
    });
  }

  return { nodes, edges, dist, prev, steps };
}

function reconstructPath(prev, source, target) {
  if (source === target) return [source];
  if (!prev[target]) return [];
  const path = [];
  let curr = target;
  while (curr) {
    path.push(curr);
    if (curr === source) break;
    curr = prev[curr];
  }
  path.reverse();
  return path[0] === source ? path : [];
}

function recomputeDijkstra() {
  stopDijkPlay();
  const nodes = ["A", "B", "C", "D", "E", "F", "G"];
  const edges = getActiveEdges();
  dijkData = runDijkstraSteps(nodes, edges, "A");
  dijkStep = 0;

  document.getElementById("sensitivity-bar").style.display =
    currentDataset === "gudang" ? "flex" : "none";
  document.getElementById("graf-title").textContent =
    currentDataset === "gudang"
      ? "Jaringan Gudang (satuan: ribu rupiah)"
      : "Jaringan Kampus (data sintetis, satuan: 10 meter)";

  renderDijkstra();
}

function renderDijkstra() {
  const { nodes, edges, dist, prev, steps } = dijkData;
  const snap = steps[dijkStep];
  const posMap = currentDataset === "gudang" ? NODE_POS_GUDANG : NODE_POS_KAMPUS;

  document.getElementById("dijk-step-label").textContent =
    `Iterasi ${snap.iter} / ${steps.length - 1}` + (snap.chosen !== "-" ? ` (Pilih ${snap.chosen})` : "");

  // Highlight jalur ke G saat sudah mencapai langkah akhir
  const pathG = dijkStep === steps.length - 1 ? reconstructPath(prev, "A", "G") : [];
  const pathEdges = new Set();
  for (let i = 0; i < pathG.length - 1; i++) {
    pathEdges.add(`${pathG[i]}-${pathG[i + 1]}`);
    pathEdges.add(`${pathG[i + 1]}-${pathG[i]}`);
  }

  // Render SVG
  const svg = document.getElementById("graf-svg");
  let html = "";
  edges.forEach(([u, v, w]) => {
    const p1 = posMap[u], p2 = posMap[v];
    const isPath = pathEdges.has(`${u}-${v}`);
    const mx = (p1.x + p2.x) / 2;
    const my = (p1.y + p2.y) / 2;
    html += `<line x1="${p1.x}" y1="${p1.y}" x2="${p2.x}" y2="${p2.y}" stroke="${isPath ? "#2563eb" : "#94a3b8"}" stroke-width="${isPath ? 4.5 : 2.2}" />`;
    html += `<rect x="${mx - 12}" y="${my - 10}" width="24" height="20" rx="5" fill="#fff" stroke="${isPath ? "#2563eb" : "#cbd5e1"}" />`;
    html += `<text x="${mx}" y="${my + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="${isPath ? "#1d4ed8" : "#334155"}">${w}</text>`;
  });

  nodes.forEach((n) => {
    const p = posMap[n];
    const isChosen = snap.chosen === n;
    const isVisited = snap.visited.has(n);
    const fill = isChosen ? "#f59e0b" : isVisited ? "#10b981" : "#ffffff";
    const stroke = isChosen ? "#b45309" : isVisited ? "#047857" : "#475569";
    const txtColor = isChosen || isVisited ? "#ffffff" : "#1e293b";
    const dVal = snap.dist[n] === Infinity ? "∞" : snap.dist[n];

    html += `<circle cx="${p.x}" cy="${p.y}" r="22" fill="${fill}" stroke="${stroke}" stroke-width="2.5" />`;
    html += `<text x="${p.x}" y="${p.y + 5}" text-anchor="middle" font-size="14" font-weight="700" fill="${txtColor}">${n}</text>`;
    html += `<text x="${p.x}" y="${p.y - 28}" text-anchor="middle" font-size="11" font-weight="700" fill="#1e293b">${dVal}</text>`;
  });
  svg.innerHTML = html;

  // Render Ringkasan Jalur
  const summaryEl = document.getElementById("dijk-summary");
  summaryEl.innerHTML = nodes
    .map((t) => {
      const p = reconstructPath(prev, "A", t);
      const cost = dist[t] === Infinity ? "∞" : dist[t];
      return `<div class="summary-item"><span><strong>A → ${t}</strong> (${p.join(" → ") || "Tak terjangkau"})</span><strong>${cost}</strong></div>`;
    })
    .join("");

  const noteEl = document.getElementById("dijk-note");
  if (currentDataset === "gudang") {
    const notes = {
      normal: "Rute normal termurah ke G: <strong>A → C → B → D → G</strong> (biaya 14 ribu rupiah).",
      putus_bc: "Jalur B–C putus: rute ke G berubah menjadi <strong>A → B → D → G</strong> (biaya 15, naik +1).",
      putus_bd: "Jalur B–D putus: rute ke D melonjak jadi 12 (lewat E) dan ke G lewat selatan <strong>A → C → F → G</strong> (biaya 15).",
      turun_fg: "Biaya F–G turun menjadi 1: rute ke G berpindah ke jalur selatan <strong>A → C → F → G</strong> (biaya 13).",
    };
    noteEl.innerHTML = notes[currentScenario];
  } else {
    noteEl.innerHTML = "Dataset <code>data/jaringan_contoh.json</code>: rute termurah A ke G memiliki total bobot <strong>" + dist.G + "</strong> (satuan 10 meter).";
  }

  // Render Tabel Iterasi
  const thead = document.querySelector("#dijk-table thead");
  const tbody = document.querySelector("#dijk-table tbody");
  thead.innerHTML = `<tr><th class="sticky-col">Iter</th><th>Dipilih</th>${nodes.map((n) => `<th>${n}</th>`).join("")}</tr>`;
  tbody.innerHTML = steps
    .map((s, idx) => {
      const activeCls = idx === dijkStep ? "row-active" : "";
      const cells = nodes
        .map((n) => {
          const val = s.dist[n] === Infinity ? "∞" : s.dist[n];
          const pr = s.prev[n] || "-";
          const cell = `${val} (${pr})`;
          return `<td>${s.visited.has(n) ? `[${cell}]` : cell}</td>`;
        })
        .join("");
      return `<tr class="${activeCls}"><td class="sticky-col">${s.iter}</td><td>${s.chosen}</td>${cells}</tr>`;
    })
    .join("");
}

function stopDijkPlay() {
  if (dijkTimer) {
    clearInterval(dijkTimer);
    dijkTimer = null;
    document.getElementById("dijk-play").textContent = "▶ Putar";
  }
}

document.querySelectorAll("[data-dataset]").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("[data-dataset]").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    currentDataset = btn.dataset.dataset;
    recomputeDijkstra();
  });
});

document.querySelectorAll("[data-scenario]").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("[data-scenario]").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    currentScenario = btn.dataset.scenario;
    recomputeDijkstra();
  });
});

document.getElementById("dijk-reset").addEventListener("click", () => { stopDijkPlay(); dijkStep = 0; renderDijkstra(); });
document.getElementById("dijk-prev").addEventListener("click", () => { stopDijkPlay(); dijkStep = Math.max(0, dijkStep - 1); renderDijkstra(); });
document.getElementById("dijk-next").addEventListener("click", () => { stopDijkPlay(); dijkStep = Math.min(dijkData.steps.length - 1, dijkStep + 1); renderDijkstra(); });
document.getElementById("dijk-play").addEventListener("click", () => {
  if (dijkTimer) return stopDijkPlay();
  document.getElementById("dijk-play").textContent = "⏸ Jeda";
  dijkTimer = setInterval(() => {
    if (dijkStep < dijkData.steps.length - 1) {
      dijkStep += 1;
      renderDijkstra();
    } else {
      stopDijkPlay();
    }
  }, 900);
});

// ======================================================
// MODUL W1: POHON BINER GUDANG (11 SIMPUL)
// ======================================================
const TREE_DATA = [
  { kode: 50, label: "Gudang Induk" },
  { kode: 25, label: "Barang Kering" },
  { kode: 75, label: "Barang Dingin" },
  { kode: 12, label: "Beras dan Biji" },
  { kode: 35, label: "Kemasan Kaleng" },
  { kode: 60, label: "Produk Susu" },
  { kode: 88, label: "Daging Beku" },
  { kode: 8, label: "Karung Beras" },
  { kode: 30, label: "Sarden Kaleng" },
  { kode: 68, label: "Keju Olahan" },
  { kode: 95, label: "Ikan Beku" },
];

function buildBST(items) {
  let root = null;
  const insert = (node, item) => {
    if (!node) return { ...item, left: null, right: null };
    if (item.kode < node.kode) node.left = insert(node.left, item);
    else if (item.kode > node.kode) node.right = insert(node.right, item);
    else node.label = item.label;
    return node;
  };
  items.forEach((it) => (root = insert(root, it)));
  return root;
}

const bstRoot = buildBST(TREE_DATA);
const TREE_COORDS = {
  50: { x: 380, y: 45 },
  25: { x: 200, y: 125 },
  75: { x: 560, y: 125 },
  12: { x: 110, y: 210 },
  35: { x: 290, y: 210 },
  60: { x: 470, y: 210 },
  88: { x: 650, y: 210 },
  8: { x: 65, y: 300 },
  30: { x: 245, y: 300 },
  68: { x: 515, y: 300 },
  95: { x: 700, y: 300 },
};

function getTraversal(root, mode) {
  const res = [];
  const walk = (n) => {
    if (!n) return;
    if (mode === "preorder") res.push({ kode: n.kode, label: n.label });
    walk(n.left);
    if (mode === "inorder") res.push({ kode: n.kode, label: n.label });
    walk(n.right);
    if (mode === "postorder") res.push({ kode: n.kode, label: n.label });
  };
  walk(root);
  return res;
}

let treeMode = "preorder";
let treeOrder = getTraversal(bstRoot, treeMode);
let treeStep = 0;
let treeTimer = null;

function renderTree() {
  const titles = {
    preorder: "Preorder (Akar → Kiri → Kanan)",
    inorder: "Inorder (Kiri → Akar → Kanan)",
    postorder: "Postorder (Kiri → Kanan → Akar)",
  };
  document.getElementById("tree-mode-title").textContent = titles[treeMode];
  document.getElementById("tree-step-label").textContent = `Langkah ${treeStep} / ${treeOrder.length}`;

  const visitedCodes = new Set(treeOrder.slice(0, treeStep).map((x) => x.kode));
  const currentCode = treeStep > 0 ? treeOrder[treeStep - 1].kode : null;

  let lines = "";
  let nodes = "";
  const draw = (n) => {
    if (!n) return;
    const p = TREE_COORDS[n.kode];
    if (n.left) {
      const c = TREE_COORDS[n.left.kode];
      lines += `<line x1="${p.x}" y1="${p.y}" x2="${c.x}" y2="${c.y}" stroke="#94a3b8" stroke-width="2" />`;
    }
    if (n.right) {
      const c = TREE_COORDS[n.right.kode];
      lines += `<line x1="${p.x}" y1="${p.y}" x2="${c.x}" y2="${c.y}" stroke="#94a3b8" stroke-width="2" />`;
    }
    draw(n.left);
    draw(n.right);

    const isCurr = n.kode === currentCode;
    const isVis = visitedCodes.has(n.kode);
    const fill = isCurr ? "#f59e0b" : isVis ? "#10b981" : "#ffffff";
    const stroke = isCurr ? "#b45309" : isVis ? "#047857" : "#475569";
    const txt = isCurr || isVis ? "#ffffff" : "#1e293b";

    nodes += `<circle cx="${p.x}" cy="${p.y}" r="20" fill="${fill}" stroke="${stroke}" stroke-width="2.2" />`;
    nodes += `<text x="${p.x}" y="${p.y + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="${txt}">${n.kode}</text>`;
    nodes += `<text x="${p.x}" y="${p.y + 32}" text-anchor="middle" font-size="9.5" fill="#475569">${n.label}</text>`;
  };
  draw(bstRoot);
  document.getElementById("tree-svg").innerHTML = lines + nodes;

  const outEl = document.getElementById("tree-output");
  outEl.innerHTML =
    treeStep === 0
      ? `<span class="small-muted">Tekan <strong>Putar</strong> atau <strong>Next ▶</strong> untuk melihat urutan kunjungan simpul.</span>`
      : treeOrder
          .slice(0, treeStep)
          .map((item, idx) => `<span class="seq-item ${idx === treeStep - 1 ? "current" : ""}">${item.kode}: ${item.label}</span>`)
          .join("");
}

function stopTreePlay() {
  if (treeTimer) {
    clearInterval(treeTimer);
    treeTimer = null;
    document.getElementById("tree-play").textContent = "▶ Putar";
  }
}

document.querySelectorAll("[data-trav]").forEach((btn) => {
  btn.addEventListener("click", () => {
    stopTreePlay();
    document.querySelectorAll("[data-trav]").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    treeMode = btn.dataset.trav;
    treeOrder = getTraversal(bstRoot, treeMode);
    treeStep = 0;
    renderTree();
  });
});

document.getElementById("tree-reset").addEventListener("click", () => { stopTreePlay(); treeStep = 0; renderTree(); });
document.getElementById("tree-prev").addEventListener("click", () => { stopTreePlay(); treeStep = Math.max(0, treeStep - 1); renderTree(); });
document.getElementById("tree-next").addEventListener("click", () => { stopTreePlay(); treeStep = Math.min(treeOrder.length, treeStep + 1); renderTree(); });
document.getElementById("tree-play").addEventListener("click", () => {
  if (treeTimer) return stopTreePlay();
  document.getElementById("tree-play").textContent = "⏸ Jeda";
  treeTimer = setInterval(() => {
    if (treeStep < treeOrder.length) {
      treeStep += 1;
      renderTree();
    } else {
      stopTreePlay();
    }
  }, 650);
});

// ======================================================
// MODUL P1: RSA & ARITMETIKA MODULAR
// ======================================================
function modPow(base, exp, mod) {
  let result = 1n;
  let b = BigInt(base) % BigInt(mod);
  let e = BigInt(exp);
  const m = BigInt(mod);
  while (e > 0n) {
    if (e % 2n === 1n) result = (result * b) % m;
    e >>= 1n;
    b = (b * b) % m;
  }
  return Number(result);
}

function renderGcdTrace(a, b) {
  const steps = [];
  let x = a, y = b;
  while (y !== 0) {
    steps.push(`${x} = ${Math.floor(x / y)} × ${y} + ${x % y}`);
    const t = x % y;
    x = y;
    y = t;
  }
  document.getElementById("rsa-gcd-val").textContent = x;
  document.getElementById("rsa-gcd-steps").innerHTML = steps.map((s) => `<div>${s}</div>`).join("");
}

let rsaActiveIndex = -1;
let rsaRunCounter = 0;

function runRsaDemo(highlightStep = false) {
  const msg = "GUDANG-A1";
  const e = 17, d = 2753, n = 3233;
  const tbody = document.querySelector("#rsa-table tbody");
  if (!tbody) return;

  const chars = [...msg];
  if (highlightStep) {
    rsaRunCounter += 1;
    rsaActiveIndex = (rsaActiveIndex + 1) % chars.length;
  }

  const cipherArr = [];
  let decoded = "";

  tbody.innerHTML = chars
    .map((ch, idx) => {
      const m = ch.charCodeAt(0);
      const c = modPow(m, e, n);
      const dec = modPow(c, d, n);
      const chOut = String.fromCharCode(dec);
      cipherArr.push(c);
      decoded += chOut;

      const isCurrent = highlightStep && idx === rsaActiveIndex;
      const rowStyle = isCurrent ? ' style="background:#fef3c7;"' : "";

      return `<tr${rowStyle}>
        <td><strong>${ch}</strong></td>
        <td>${m}</td>
        <td>${c}</td>
        <td>${dec}</td>
        <td><strong>${chOut}</strong></td>
      </tr>`;
    })
    .join("");

  const statusNote = highlightStep
    ? `Klik ke-${rsaRunCounter}: menyorot karakter ke-${rsaActiveIndex + 1} dari ${chars.length} (<strong>${chars[rsaActiveIndex]}</strong>).<br/>`
    : "";

  const finalEl = document.getElementById("rsa-final");
  if (finalEl) {
    finalEl.innerHTML =
      `${statusNote}Ciphertext penuh: <code>[${cipherArr.join(", ")}]</code><br/>Hasil dekripsi penuh: <strong>${decoded}</strong> (cocok 100% dengan pesan awal).`;
  }
}

const rsaBtn = document.getElementById("rsa-run-btn");
if (rsaBtn) {
  rsaBtn.addEventListener("click", () => runRsaDemo(true));
}

// ======================================================
// PANDUAN & CHECKLIST (localStorage)
// ======================================================
const CHECK_ITEMS = [
  "Lengkapi identitas penulis, NIM, dan dosen di README.md",
  "Isi METADATA.md dan PERNYATAAN.md (penggunaan AI)",
  "Jalankan python -m unittest discover -s tests -v (semua lulus)",
  "Tempelkan keluaran penuh pohon_biner.py & rsa_modular.py ke README.md",
  "Lengkapi laporan di docs/LAPORAN_TEMPLAT.md dan ekspor ke PDF",
  "Aktifkan GitHub Actions & pastikan workflow hijau",
  "Aktifkan GitHub Pages untuk menayangkan SPA ini",
];

const STORAGE_KEY = "uas_matdis_checklist_v1";

function loadChecklistState() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY)) || {};
  } catch {
    return {};
  }
}

function renderChecklist() {
  const state = loadChecklistState();
  const wrap = document.getElementById("checklist-items");
  wrap.innerHTML = CHECK_ITEMS.map((text, i) => {
    const checked = state[i] ? "checked" : "";
    return `<label class="check-row"><input type="checkbox" data-check="${i}" ${checked} /><span>${text}</span></label>`;
  }).join("");

  const doneCount = CHECK_ITEMS.filter((_, i) => state[i]).length;
  const pct = Math.round((doneCount / CHECK_ITEMS.length) * 100);
  document.getElementById("progress-fill").style.width = `${pct}%`;
  document.getElementById("progress-text").textContent = `${doneCount}/${CHECK_ITEMS.length} (${pct}%)`;

  wrap.querySelectorAll("input[type='checkbox']").forEach((cb) => {
    cb.addEventListener("change", () => {
      const next = loadChecklistState();
      next[cb.dataset.check] = cb.checked;
      localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
      renderChecklist();
    });
  });
}

document.getElementById("check-reset").addEventListener("click", () => {
  localStorage.removeItem(STORAGE_KEY);
  renderChecklist();
});

// Inisialisasi Awal
recomputeDijkstra();
renderTree();
renderGcdTrace(252, 105);
runRsaDemo();
renderChecklist();
