async function fetchTrades() {
    const res = await fetch("http://127.0.0.1:5000/trades");
    const trades = await res.json();
    const tbody = document.querySelector("#trades-table tbody");
    tbody.innerHTML = "";
    trades.forEach(trade => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td>${trade.id}</td>
            <td>${trade.symbol}</td>
            <td>${trade.direction}</td>
            <td>${trade.price}</td>
            <td>${trade.status}</td>
            <td>${trade.timestamp}</td>
        `;
        tbody.appendChild(tr);
    });
}

setInterval(fetchTrades, 2000);
fetchTrades();