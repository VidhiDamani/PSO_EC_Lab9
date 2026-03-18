async function runPSO() {
    let dim = document.getElementById("dim").value;
    let func = document.getElementById("func").value;
    let lb = document.getElementById("lb").value;
    let ub = document.getElementById("ub").value;

    let resultBox = document.getElementById("result");
    resultBox.innerText = "Running...";

    let res = await fetch("/run", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({dim, func, lb, ub})
    });

    let data = await res.json();

    if (data.error) {
        resultBox.innerText = data.error;
        resultBox.className = "error";
        return;
    }

    resultBox.className = "";
    resultBox.innerText =
        "Best: " + JSON.stringify(data.best) +
        " | Value: " + data.value.toFixed(4);

    draw(data.history, data.lb, data.ub);
}

function draw(history, lb, ub) {
    let canvas = document.getElementById("canvas");
    let ctx = canvas.getContext("2d");

    let width = canvas.width;
    let height = canvas.height;

    let i = 0;

    let interval = setInterval(() => {
        ctx.clearRect(0, 0, width, height);

        let particles = history[i];

        particles.forEach(p => {
            let x = (p[0] - lb) / (ub - lb) * width;
            let y = height - ((p[1] - lb) / (ub - lb) * height);

            x = Math.max(5, Math.min(width - 5, x));
            y = Math.max(5, Math.min(height - 5, y));

            ctx.beginPath();
            ctx.arc(x, y, 4, 0, 2 * Math.PI);
            ctx.fillStyle = "#2c7be5";
            ctx.fill();
        });

        i++;
        if (i >= history.length) clearInterval(interval);

    }, 200);
}