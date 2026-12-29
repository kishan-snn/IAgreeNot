const LABEL_NAMES = {
  0: "Data Retention",
  1: "Data Security",
  2: "Do Not Track",
  3: "First Party Collection/Use",
  4: "International and Specific Audiences",
  5: "Introductory/Generic",
  6: "Policy Change",
  7: "Practice Not Covered",
  8: "Privacy Contact Information",
  9: "Third Party Sharing/Collection",
  10: "User Access, Edit and Deletion",
  11: "User Choice/Control",
};

async function highlightRiskyParagraphs() {
    const urlAndTitle = (window.location.href + " " + document.title).toLowerCase();
    if (!/privacy|policy|terms|legal|data/.test(urlAndTitle)) return;
    const paragraphs = Array.from(document.querySelectorAll("p"))
        .filter((p) => p.innerText.trim().length > 20);

    if (paragraphs.length === 0) return;

    try {
        for(const p of paragraphs) {
            const text = p.innerText.trim();
            const predictions = await predictText(text, 0.65);

            if (predictions.length > 0) {
                p.classList.add("iagreenot-highlight");
                p.title = predictions
                  .map((pred) => `${LABEL_NAMES[pred.label]} (${Math.round(pred.score * 100)}%)`)
                  .join(", ");
            }
        }
    } catch (err) {
        console.error("IAgreeNot model error", err);
    }
}
highlightRiskyParagraphs();