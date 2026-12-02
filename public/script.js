const $ = id => document.getElementById(id);
const runBtn = $("runBtn");

function setBar(barId, valueId, value, max) {
  const width = max === 0 ? 0 : Math.max(value > 0 ? 1 : 0, (value / max) * 100);
  $(barId).style.width = width + "%";
  $(valueId).textContent = value.toFixed(4);
}

runBtn.addEventListener("click", async () => {
  $("error").textContent = "";
  $("results").hidden = true;
  $("loading").hidden = false;
  runBtn.disabled = true;
  try {
    const response = await fetch("/benchmark", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        count: $("count").value,
        capacity: $("capacity").value,
        searches: $("searches").value
      })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Benchmark failed.");

    $("loadFactor").textContent = data.load_factor;
    $("productCount").textContent = data.product_count.toLocaleString();
    $("searchCount").textContent = data.searches.toLocaleString();
    $("chainInsert").textContent = data.chaining.insert_ms.toFixed(4) + " ms";
    $("chainSearch").textContent = data.chaining.search_ms.toFixed(4) + " ms";
    $("chainSample").textContent = data.chaining.sample_product;
    $("probeInsert").textContent = data.open_addressing.insert_ms.toFixed(4) + " ms";
    $("probeSearch").textContent = data.open_addressing.search_ms.toFixed(4) + " ms";
    $("probeSample").textContent = data.open_addressing.sample_product;

    const values = [
      data.chaining.insert_ms, data.open_addressing.insert_ms,
      data.chaining.search_ms, data.open_addressing.search_ms
    ];
    const max = Math.max(...values, 0.0001);
    setBar("barCI", "valCI", values[0], max);
    setBar("barOI", "valOI", values[1], max);
    setBar("barCS", "valCS", values[2], max);
    setBar("barOS", "valOS", values[3], max);
    $("results").hidden = false;
  } catch (err) {
    $("error").textContent = err.message;
  } finally {
    $("loading").hidden = true;
    runBtn.disabled = false;
  }
});


function renderLive(state) {
  const chain = $("chainVisual");
  const open = $("openVisual");
  chain.innerHTML = "";
  open.innerHTML = "";
  state.chaining.forEach(bucket => {
    const row = document.createElement("div");
    row.className = "hash-cell";
    const idx = document.createElement("span");
    idx.className = "hash-index";
    idx.textContent = bucket.index;
    const content = document.createElement("div");
    content.className = "hash-content";
    if (!bucket.items.length) {
      const empty = document.createElement("span");
      empty.className = "empty-slot";
      empty.textContent = "empty bucket";
      content.appendChild(empty);
    } else {
      bucket.items.forEach((item, i) => {
        const chip = document.createElement("span");
        chip.className = "product-chip" + (bucket.items.length > 1 ? " collision-chip" : "");
        chip.textContent = item.id + " · " + item.name;
        content.appendChild(chip);
        if (i < bucket.items.length - 1) {
          const arrow = document.createElement("span");
          arrow.className = "empty-slot";
          arrow.textContent = "→";
          content.appendChild(arrow);
        }
      });
    }
    row.append(idx, content);
    chain.appendChild(row);
  });

  state.open_addressing.forEach(slot => {
    const row = document.createElement("div");
    row.className = "hash-cell";
    const idx = document.createElement("span");
    idx.className = "hash-index";
    idx.textContent = slot.index;
    const content = document.createElement("div");
    content.className = "hash-content";
    const chip = document.createElement("span");
    if (slot.id) {
      chip.className = "product-chip";
      chip.textContent = slot.id + " · " + slot.name;
    } else {
      chip.className = "empty-slot";
      chip.textContent = "empty slot";
    }
    content.appendChild(chip);
    row.append(idx, content);
    open.appendChild(row);
  });
}

async function refreshLive() {
  const response = await fetch("/live/reset", {method: "POST"});
  const state = await response.json();
  renderLive(state);
}
$("insertBtn").addEventListener("click", async () => {
  const message = $("liveMessage");
  message.className = "live-message";
  try {
    const response = await fetch("/live/insert", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({product_id: $("productId").value, product_name: $("productName").value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not insert product.");
    renderLive(data);
    message.textContent = data.message + " Hash index: " + data.hash_index + ".";
    $("productId").value = "";
    $("productName").value = "";
  } catch (err) {
    message.className = "live-message error-msg";
    message.textContent = err.message;
  }
});
$("resetBtn").addEventListener("click", async () => {
  const response = await fetch("/live/reset", {method: "POST"});
  const data = await response.json();
  renderLive(data);
  $("liveMessage").className = "live-message";
  $("liveMessage").textContent = data.message;
});
refreshLive();
