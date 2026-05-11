async function checkURL() {

    const url = document.getElementById("urlInput").value;

    const response = await fetch('/check', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({url: url})
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = `
        <h2>${data.risk}</h2>
        <p>Threat Score: ${data.score}</p>
        <p>${data.reasons.join("<br>")}</p>
    `;
}