const API_URL = "http://127.0.0.1:8000/predict";

async function highlightRiskyParagraphs() {
    const paragraphs = Array.from(document.querySelectorAll("p"))
        .filter((p) => p.innerText.trim().length > 20);

    if (paragraphs.length === 0) return;

    const texts = paragraphs.map((p) => p.innerText.trim());

    try {
        const res = await fetch(API_URL, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({texts})
        });

        const data = await res.json();

        data.predictions.forEach((labels, index) => {
            if(labels.length > 0) {
                const p = paragraphs[index];
                p.classList.add("iagreenot-highlight")
                p.title = `IAgreeNot labels: [${labels.join(",")}]`;
            }
        });
    } catch (err) {
        console.error("IAgreeNot API error", err);
    }
}
highlightRiskyParagraphs();