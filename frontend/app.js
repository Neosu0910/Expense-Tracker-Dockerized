const API = "http://localhost:8000";

async function loadExpenses() {
  const res = await fetch(`${API}/expenses`);
  const data = await res.json();

  const list = document.getElementById("expense-list");
  const totalEl = document.getElementById("total");

  list.innerHTML = "";
  let total = 0;

  data.forEach((e) => {
    total += e.cost;
    const li = document.createElement("li");
    li.innerHTML = `
      <span>${e.name}</span>
      <span>${e.cost.toFixed(2)} 元</span>
      <button class="delete-btn" onclick="deleteExpense(${e.id})">刪除</button>
    `;
    list.appendChild(li);
  });

  totalEl.textContent = total.toFixed(2);
}

async function deleteExpense(id) {
  await fetch(`${API}/expenses/${id}`, { method: "DELETE" });
  loadExpenses();
}

document.getElementById("expense-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const name = document.getElementById("name").value.trim();
  const cost = parseFloat(document.getElementById("cost").value);

  await fetch(`${API}/expenses`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, cost }),
  });

  e.target.reset();
  loadExpenses();
});

loadExpenses();
