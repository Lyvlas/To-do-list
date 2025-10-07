const API = "http://127.0.0.1:8000/tarefas";

async function carregarTarefas() {
    const res = await fetch(API);
    const tarefas = await res.json();
    const lista = document.getElementById("lista");
    lista.innerHTML = "";
    tarefas.forEach(t => {
        const li = document.createElement("li");
        li.innerHTML = `
            <input type="checkbox" ${t.concluida ? "checked" : ""} onchange="toggleTarefa('${t.id}', '${t.titulo}', this.checked)">
            ${t.titulo}
            <button onclick="deletarTarefa('${t.id}')">❌</button>
        `;
        lista.appendChild(li);
    });
}

async function addTarefa() {
    const titulo = document.getElementById("tarefaInput").value;
    if (!titulo) return;
    await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ titulo, concluida: false })
    });
    document.getElementById("tarefaInput").value = "";
    carregarTarefas();
}

async function toggleTarefa(id, titulo, concluida) {
    await fetch(`${API}/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ titulo, concluida })
    });
    carregarTarefas();
}

async function deletarTarefa(id) {
    await fetch(`${API}/${id}`, { method: "DELETE" });
    carregarTarefas();
}

carregarTarefas();
