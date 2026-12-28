const KEYWORDS = [
    "third party",
    "third-party",
    "sell your personal",
    "share your information",
    "do not track",
    "information we collect"
];

function highlightRiskyParagraphs() {
    const paragraphs = document.querySelectorAll("p");

    for (const p of paragraphs) {
        const text = p.innerText.toLowerCase();
        const matched = KEYWORDS.some((word) => text.includes(word));

        if (matched) {
            p.classList.add("iagreenot-highlight");
        }
    }
}

highlightRiskyParagraphs();