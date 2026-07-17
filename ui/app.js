
let cy = null;

// ============================
// DASHBOARD LOAD
// ============================

async function loadDashboard() {

  const res = await fetch("/investigate/dashboard");
  const data = await res.json();

  const metrics = document.getElementById("metrics");

  metrics.innerHTML = `
    <div class="metric"><h3>Total Transactions</h3><span>${data.total_transactions}</span></div>
    <div class="metric"><h3>Total Wallets</h3><span>${data.total_wallets}</span></div>
    <div class="metric"><h3>Flagged Wallets</h3><span>${data.flagged_wallets}</span></div>
    <div class="metric"><h3>Total Blocks</h3><span>${data.total_blocks}</span></div>
    <div class="metric"><h3>High Risk</h3><span>${data.risk_breakdown.high}</span></div>
    <div class="metric"><h3>Medium Risk</h3><span>${data.risk_breakdown.medium}</span></div>
    <div class="metric"><h3>Low Risk</h3><span>${data.risk_breakdown.low}</span></div>
  `;

  const top = document.getElementById("top-wallets");

  top.innerHTML = data.top_wallets.map(w => `
   <div class="wallet-row">
     <span class="wallet-full">${w.wallet}</span>
      <strong>${w.max_score.toFixed(2)}</strong>
    </div>
  `).join("");

}


// ============================
// GRAPH RENDER
// ============================

function renderGraph(data) {

  const container = document.getElementById("graph");
  container.innerHTML = "";

  if (!data.wallets || data.wallets.length <= 1) {
    container.innerHTML =
      `<div class="empty">No transaction network found.</div>`;
    return;
  }

  const nodes = data.wallets.map(w => ({
    data: { id: w, label: w.slice(0, 8) }
  }));

  const edges = data.edges.map(e => ({
    data: {
      id: `${e.from}-${e.to}-${e.tx_id}`,
      source: e.from,
      target: e.to,
      amount: e.amount
    }
  }));

  cy = cytoscape({
    container,
    elements: [...nodes, ...edges],
    layout: { name: "cose", animate: true },
    style: [
      {
        selector: "node",
        style: {
          "background-color": "#22d3ee",
          width: 35,
          height: 35
        }
      },
      {
        selector: "edge",
        style: {
          width: 2,
          "line-color": "#fb923c",
          "target-arrow-shape": "triangle",
          "target-arrow-color": "#fb923c"
        }
      }
    ]
  });

  cy.fit();
}


// ============================
// ANALYZE WALLET
// ============================

async function analyze() {

  const wallet = document.getElementById("wallet").value.trim();

  if (!wallet) {
    alert("Enter wallet address");
    return;
  }

  document.getElementById("risk").innerHTML = "Loading risk analysis...";
  document.getElementById("results").innerHTML = "";
  document.getElementById("graph").innerHTML = "Loading transaction graph...";

  try {

    const riskRes = await fetch(`/investigate/risk/${wallet}`);

    if (!riskRes.ok) {
      throw new Error("Risk endpoint failed");
    }

    const risk = await riskRes.json();

    document.getElementById("risk").innerHTML = `
      <h3>Wallet Risk Profile</h3>
      <pre>${JSON.stringify(risk, null, 2)}</pre>
    `;

    const flowRes = await fetch(`/investigate/flow/${wallet}?depth=3`);

    if (!flowRes.ok) {
      throw new Error("Flow endpoint failed");
    }

    const flow = await flowRes.json();

    renderGraph(flow);

  } catch (err) {

    console.error(err);

    document.getElementById("risk").innerHTML =
      `<div class="error">Error loading wallet analysis</div>`;

    document.getElementById("graph").innerHTML =
      `<div class="error">Could not render transaction graph</div>`;
  }
}


// ============================
// RINGS
// ============================

async function loadRings() {

  const res = await fetch(`/investigate/rings?min_edges=3`);
  const data = await res.json();

  if (!data.rings || data.rings.length === 0) {

    document.getElementById("risk").innerHTML =
      "<div>No laundering rings detected.</div>";

    return;
  }

  document.getElementById("risk").innerHTML =
    "<h3>Laundering Rings</h3><pre>" +
    JSON.stringify(data.rings, null, 2) +
    "</pre>";
}


// ============================
// LAYERING
// ============================

async function loadLayering() {

  document.getElementById("graph").innerHTML = "";
  document.getElementById("risk").innerHTML = "";

  try {

    const res = await fetch(
      `/investigate/layering?min_hops=3&window_sec=600&min_amount=50`
    );

    const data = await res.json();

    if (!data.chains || data.chains.length === 0) {

      document.getElementById("graph").innerHTML =
        `<div class="empty">No layering paths detected.</div>`;

      return;
    }

    let html = `<h3>Layering Chains Detected (${data.chains_found})</h3>`;

    data.chains.forEach((chain, idx) => {

      html += `<div class="chain">
        <strong>Chain ${idx + 1}</strong><br/>`;

      chain.forEach(tx => {

        html += `
          ${tx.from.slice(0, 6)} → ${tx.to.slice(0, 6)}
          | ${tx.amount}
          | ${new Date(tx.timestamp * 1000).toLocaleString()}
          <br/>
        `;
      });

      html += `</div><br/>`;
    });

    document.getElementById("graph").innerHTML = html;

  } catch (err) {

    console.error(err);

    document.getElementById("graph").innerHTML =
      `<div class="empty">Error loading layering detection</div>`;
  }
}


// ============================
// SAR
// ============================

async function generateSAR() {

  const wallet = document.getElementById("wallet").value.trim();

  if (!wallet) {
    alert("Enter wallet address");
    return;
  }

  const panel = document.getElementById("summary");
  panel.innerHTML = "Generating SAR...";

  try {

    const res = await fetch(`/investigate/sar/${wallet}`);
    const sar = await res.json();

    panel.innerHTML = `
      <h3>📄 Suspicious Activity Report</h3>
      <pre>${JSON.stringify(sar, null, 2)}</pre>
    `;

  } catch (err) {

    console.error(err);
    panel.innerHTML = "❌ Error generating SAR";
  }
}


// ============================
// LOAD HOME
// ============================

window.onload = () => {
  loadDashboard();
};


// ============ MENU DROPDOWN ============

function toggleMenu() {
  const menu = document.getElementById("menu");
  if (!menu) return;

  menu.style.display =
    menu.style.display === "block" ? "none" : "block";
}
// ================= FLOW OF WALLET =================


// ============================
// FLOW PAGE HANDLER
// ============================

async function analyzeFlow() {

  const wallet = document.getElementById("wallet-flow").value.trim();

  if (!wallet) {
    alert("Enter wallet address");
    return;
  }

  const graphBox = document.getElementById("graph");
  const resultsBox = document.getElementById("results");

  if (graphBox) graphBox.innerHTML = "Loading transaction graph...";
  if (resultsBox) resultsBox.innerHTML = "Loading full intelligence...";

  try {

    const flowRes = await fetch(`/investigate/flow/${wallet}?depth=4`);
    const flow = await flowRes.json();

    renderGraph(flow);

    if (resultsBox) {
      resultsBox.innerHTML =
        `<h3>Full Flow Intelligence</h3><pre>${JSON.stringify(flow, null, 2)}</pre>`;
    }

  } catch (err) {

    console.error(err);

    if (graphBox) {
      graphBox.innerHTML = `<div class="error">Flow lookup failed</div>`;
    }

  }
}