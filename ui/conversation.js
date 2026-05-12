async function loadJson(path) {
  const res = await fetch(path, { cache: "no-store" });
  if (!res.ok) throw new Error(`Failed to load ${path}: ${res.status}`);
  return res.json();
}

function renderMeta(target, conv) {
  const p = conv.provenance || {};
  const tags = Array.isArray(conv.tags) && conv.tags.length ? ` | tags: ${conv.tags.join(", ")}` : "";
  target.textContent = `state: ${conv.lifecycle_state} | model: ${p.provider || "unknown"}/${p.model_name || "unknown"} (${p.model_version || "unknown"})${tags}`;
}

function renderTurns(target, conv) {
  target.innerHTML = "";
  const participants = new Map((conv.participants || []).map(x => [x.id, x.label || x.id]));
  for (const t of conv.turns || []) {
    const card = document.createElement("article");
    card.className = "turn-item";

    const speaker = document.createElement("span");
    speaker.className = "speaker";
    speaker.textContent = participants.get(t.speaker) || t.speaker || "Unknown";

    const content = document.createElement("div");
    content.textContent = t.content || "";

    card.appendChild(speaker);
    card.appendChild(content);
    target.appendChild(card);
  }
}

async function main() {
  const id = new URLSearchParams(window.location.search).get("id");
  const titleEl = document.getElementById("conversation-title");
  const metaEl = document.getElementById("conversation-meta");
  const turnsEl = document.getElementById("turn-list");

  if (!id) {
    titleEl.textContent = "Conversation not specified";
    metaEl.textContent = "Missing conversation id in query string.";
    return;
  }

  const index = await loadJson("../corpus/index.json");
  const item = (index.conversations || []).find(x => x.conversation_id === id);
  if (!item) {
    titleEl.textContent = "Conversation not found";
    metaEl.textContent = `No conversation matches: ${id}`;
    return;
  }

  const conv = await loadJson(`../${item.path}`);
  titleEl.textContent = conv.title || item.title || "Conversation";
  renderMeta(metaEl, conv);
  renderTurns(turnsEl, conv);
}

main().catch((err) => {
  document.getElementById("conversation-title").textContent = "Load error";
  document.getElementById("conversation-meta").textContent = err.message;
});
