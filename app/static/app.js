const SESSION_KEY = "cursor-facts-session";

const $ = (id) => document.getElementById(id);

function sessionId() {
  let id = localStorage.getItem(SESSION_KEY);
  if (!id) {
    id = crypto.randomUUID();
    localStorage.setItem(SESSION_KEY, id);
  }
  return id;
}

function headers() {
  return {
    "Content-Type": "application/json",
    "X-Session-Id": sessionId(),
  };
}

function escapeHtml(text) {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function renderAnswer(text) {
  const escaped = escapeHtml(text);
  const withBold = escaped.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  const withCode = withBold.replace(/`([^`]+)`/g, "<code>$1</code>");
  return withCode
    .split(/\n{2,}/)
    .map((block) => `<p>${block.replaceAll("\n", "<br />")}</p>`)
    .join("");
}

async function loadStatus() {
  const res = await fetch("/api/status");
  if (!res.ok) throw new Error("Could not load the index.");
  const data = await res.json();
  $("meta-passages").textContent = String(data.passages);
  $("meta-briefs").textContent = String(data.briefs);

  const list = $("briefs");
  list.innerHTML = "";
  for (const doc of data.documents) {
    const li = document.createElement("li");
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "brief";
    btn.innerHTML = `
      <span class="brief-cat">${escapeHtml(doc.category)}</span>
      <span class="brief-title">${escapeHtml(doc.title)}</span>
      <span class="brief-count">${doc.passages} passages</span>
    `;
    btn.addEventListener("click", () => {
      $("question").value = `Summarize ${doc.title} for someone new to Cursor.`;
      $("question").focus();
    });
    li.appendChild(btn);
    list.appendChild(li);
  }
}

function appendTurn(question, answer, sources, pending) {
  const empty = $("empty-state");
  if (empty) empty.remove();

  const article = document.createElement("article");
  article.className = "turn";
  article.innerHTML = `
    <p class="turn-q">Asked</p>
    <h2></h2>
    <div class="answer"></div>
  `;
  article.querySelector("h2").textContent = question;

  const body = article.querySelector(".answer");
  if (pending) {
    body.innerHTML = `<p class="pending">${escapeHtml(pending)}</p>`;
  } else {
    body.innerHTML = renderAnswer(answer);
    if (sources && sources.length) {
      const ul = document.createElement("ul");
      ul.className = "sources";
      for (const src of sources) {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = src.url;
        a.target = "_blank";
        a.rel = "noreferrer";
        a.textContent = src.title;
        li.appendChild(a);
        ul.appendChild(li);
      }
      article.appendChild(ul);
    }
  }

  const thread = $("thread");
  thread.appendChild(article);
  thread.scrollTop = thread.scrollHeight;
  return article;
}

async function ask(question) {
  const err = $("form-error");
  err.hidden = true;
  const btn = $("ask-btn");
  btn.disabled = true;

  const article = appendTurn(question, "", [], "Searching the shelf.");
  const body = article.querySelector(".answer");

  try {
    const res = await fetch("/api/ask", {
      method: "POST",
      headers: headers(),
      body: JSON.stringify({ question }),
    });
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.detail || "Ask failed.");
    }
    body.innerHTML = renderAnswer(data.answer);
    if (data.sources && data.sources.length) {
      const cap = document.createElement("p");
      cap.className = "turn-q";
      cap.textContent = "Sources";
      article.appendChild(cap);
      const ul = document.createElement("ul");
      ul.className = "sources";
      for (const src of data.sources) {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = src.url;
        a.target = "_blank";
        a.rel = "noreferrer";
        a.textContent = src.title;
        li.appendChild(a);
        ul.appendChild(li);
      }
      article.appendChild(ul);
    }
    const thread = $("thread");
    thread.scrollTop = thread.scrollHeight;
  } catch (e) {
    err.textContent = e.message || "Something went wrong.";
    err.hidden = false;
    body.innerHTML = `<p class="pending">The desk could not finish that question.</p>`;
  } finally {
    btn.disabled = false;
  }
}

$("ask-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const field = $("question");
  const question = field.value.trim();
  if (!question) return;
  field.value = "";
  field.focus();
  ask(question);
});

$("clear-btn").addEventListener("click", async () => {
  await fetch("/api/clear", { method: "POST", headers: headers() });
  location.reload();
});

$("starters").addEventListener("click", (event) => {
  const btn = event.target.closest("button[data-q]");
  if (!btn) return;
  ask(btn.dataset.q);
});

document.getElementById("question").addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    $("ask-form").requestSubmit();
  }
});

loadStatus().catch((e) => {
  const err = $("form-error");
  err.textContent = e.message;
  err.hidden = false;
});
