async function loadJson(path) {
  const res = await fetch(path, { cache: "no-store" });
  if (!res.ok) throw new Error(`Failed to load ${path}: ${res.status}`);
  return res.json();
}

function toConversationLink(item) {
  const q = new URLSearchParams({ id: item.conversation_id });
  return `./conversation.html?${q.toString()}`;
}

function renderList(target, items) {
  target.innerHTML = "";
  for (const item of items) {
    const li = document.createElement("li");
    const a = document.createElement("a");
    a.href = toConversationLink(item);
    a.className = "result-link";
    a.innerHTML = `<strong>${item.title}</strong><br><small>${item.lifecycle_state}</small>`;
    li.appendChild(a);
    target.appendChild(li);
  }
}

async function main() {
  const searchInput = document.getElementById("search-input");
  const listTitle = document.getElementById("list-title");
  const resultsEl = document.getElementById("conversation-results");

  const index = await loadJson("../corpus/index.json");
  const all = index.conversations || [];

  renderList(resultsEl, all.slice(0, 20));

  searchInput.addEventListener("input", () => {
    const q = searchInput.value.trim().toLowerCase();
    if (!q) {
      listTitle.textContent = "Top conversations";
      renderList(resultsEl, all.slice(0, 20));
      return;
    }

    listTitle.textContent = "Search results";
    const hits = all.filter(x => (x.title || "").toLowerCase().includes(q));
    renderList(resultsEl, hits);
  });
}

main().catch((err) => {
  const listTitle = document.getElementById("list-title");
  const resultsEl = document.getElementById("conversation-results");
  listTitle.textContent = "Load error";
  resultsEl.innerHTML = `<li><span class=\"meta\">${err.message}</span></li>`;
});
