window.onload = () => {
    const bar = document.getElementById("progressBar");
    if (bar) {
        let score = bar.getAttribute("data-score");
        setTimeout(() => {
            bar.style.width = score + "%";
        }, 300);
    }
};