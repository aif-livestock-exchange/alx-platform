window.ALXCharts = {
    line(canvas, labels, values, unit = "") {
        if (!canvas) return;

        const ctx = canvas.getContext("2d");
        const w = canvas.width = 900;
        const h = canvas.height = 360;
        const pad = 65;

        ctx.clearRect(0, 0, w, h);
        ctx.fillStyle = "#F8F6EF";
        ctx.fillRect(0, 0, w, h);

        const data = values.map(Number);

        if (!data.length || data.some(v => !Number.isFinite(v))) {
            ctx.fillStyle = "#242424";
            ctx.font = "16px Arial";
            ctx.fillText("No valid chart data available", pad, h / 2);
            return;
        }

        const max = Math.max(...data, 1);
        const min = Math.min(...data, 0);
        const range = max - min || 1;

        const x = i => pad + (w - 2 * pad) * i /
            Math.max(data.length - 1, 1);

        const y = v => h - pad -
            (v - min) / range * (h - 2 * pad);

        ctx.font = "13px Arial";

        for (let i = 0; i <= 5; i++) {
            const value = min + range * i / 5;
            const py = y(value);

            ctx.strokeStyle = "#DDDDDD";
            ctx.beginPath();
            ctx.moveTo(pad, py);
            ctx.lineTo(w - pad, py);
            ctx.stroke();

            ctx.fillStyle = "#242424";
            ctx.textAlign = "right";
            ctx.fillText(value.toLocaleString(undefined, {
                maximumFractionDigits: 1
            }), pad - 8, py + 4);
        }

        ctx.strokeStyle = "#163B2B";
        ctx.lineWidth = 3;
        ctx.beginPath();

        data.forEach((v, i) => {
            if (i === 0) ctx.moveTo(x(i), y(v));
            else ctx.lineTo(x(i), y(v));
        });

        ctx.stroke();

        data.forEach((v, i) => {
            ctx.fillStyle = "#C5A45D";
            ctx.beginPath();
            ctx.arc(x(i), y(v), 5, 0, Math.PI * 2);
            ctx.fill();

            if (data.length <= 10 || i % Math.ceil(data.length / 10) === 0) {
                ctx.fillStyle = "#242424";
                ctx.textAlign = "center";
                ctx.fillText(String(labels[i] || ""), x(i), h - 30);
            }
        });

        ctx.textAlign = "left";
        ctx.fillStyle = "#163B2B";
        ctx.fillText(unit, pad, 20);

        canvas.style.maxWidth = "100%";
        canvas.style.height = "auto";
    }
};
