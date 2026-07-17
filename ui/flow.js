async function runFlow() {

  const wallet = document.getElementById("wallet").value.trim();

  if (!wallet) {
    alert("Enter wallet address");
    return;
  }

  document.getElementById("graph").innerHTML = "Loading transaction graph...";

  try {

    const res = await fetch(`/investigate/flow/${wallet}?depth=3`);

    if (!res.ok) throw new Error("Flow failed");

    const data = await res.json();

    renderGraph(data);

  } catch (err) {

    console.error(err);

    document.getElementById("graph").innerHTML =
      "<div>Error loading wallet flow</div>";
  }
}


// ============================
// GRAPH RENDER (same as dashboard)
// ============================

function renderGraph(data) {

  const container = document.getElementById("graph");
  container.innerHTML = "";

  if (!data.wallets || data.wallets.length <= 1) {
    container.innerHTML =
      `<div>No transaction network found.</div>`;
    return;
  }

  const nodes = data.wallets.map(w => ({
    data: { id: w, label: w.slice(0, 8) }
  }));

  const edges = data.edges.map(e => ({
    data: {
      id: `${e.from}-${e.to}-${e.tx_id}`,
      source: e.from,
      target: e.to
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

async function runFlow() {

  const wallet = document.getElementById("wallet").value.trim();

  if (!wallet) {
    alert("Enter wallet address");
    return;
  }

  document.getElementById("graph").innerHTML =
    "Loading transaction graph...";

  try {

    const res = await fetch(
      `/investigate/flow/${wallet}?depth=3`
    );

    const data = await res.json();

    renderGraph(data);

  } catch (err) {

    console.error(err);

    document.getElementById("graph").innerHTML =
      "<div>Error loading flow analysis</div>";
  }
}