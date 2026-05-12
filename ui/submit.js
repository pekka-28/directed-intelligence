function proposeTitleFromUrl(url) {
  try {
    const u = new URL(url);
    const id = u.pathname.split("/").filter(Boolean).pop() || "conversation";
    return `Imported conversation ${id}`;
  } catch {
    return "Imported conversation";
  }
}

function proposeTagsFromUrl(url) {
  const tags = ["submission", "shared-link"];
  if ((url || "").includes("chatgpt.com/share/")) tags.push("chatgpt");
  return tags;
}

async function submitToBackend(payload) {
  const base = (window.SUBMISSION_API_BASE || "").replace(/\/$/, "");
  const res = await fetch(`${base}/api/submissions`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Accept": "application/json"
    },
    body: JSON.stringify(payload)
  });

  let body = null;
  try { body = await res.json(); } catch { body = null; }

  if (!res.ok) {
    const detail = body?.error || body?.message || `HTTP ${res.status}`;
    throw new Error(`Submission failed: ${detail}`);
  }

  return body || { status: "queued" };
}

function bindSubmitPage() {
  const form = document.getElementById("submit-form");
  const fetchButton = document.getElementById("fetch-button");
  const submitButton = document.getElementById("submit-button");
  const locationInput = document.getElementById("conversation-location");

  const stage = document.getElementById("metadata-stage");
  const titleInput = document.getElementById("meta-title");
  const tagsInput = document.getElementById("meta-tags");
  const descInput = document.getElementById("meta-description");

  const status = document.getElementById("submit-status");
  const payloadView = document.getElementById("submit-payload");

  fetchButton.addEventListener("click", () => {
    const shareUrl = locationInput.value.trim();
    if (!shareUrl) {
      status.textContent = "Provide conversation location before Fetch.";
      return;
    }

    titleInput.value = titleInput.value.trim() || proposeTitleFromUrl(shareUrl);
    tagsInput.value = tagsInput.value.trim() || proposeTagsFromUrl(shareUrl).join(", ");

    stage.hidden = false;
    fetchButton.hidden = true;
    submitButton.hidden = false;
    status.textContent = "Metadata fetched. Review and update fields, then Submit.";
  });

  form.addEventListener("submit", async (ev) => {
    ev.preventDefault();

    const payload = {
      share_url: locationInput.value.trim(),
      title: titleInput.value.trim(),
      tags: tagsInput.value.split(",").map(x => x.trim()).filter(Boolean),
      preservation_intent: descInput.value.trim(),
      submitted_at_utc: new Date().toISOString()
    };

    payloadView.textContent = JSON.stringify(payload, null, 2);
    status.textContent = "Submitting...";

    try {
      const result = await submitToBackend(payload);
      const ref = result.submission_id ? ` (${result.submission_id})` : "";
      status.textContent = `Submitted${ref}.`;
    } catch (err) {
      status.textContent = err.message;
    }
  });
}

bindSubmitPage();


