# IAgreeNot

A browser extension with live web demo that highlights privacy policy clauses locally in your browser, no backend or API required.

It uses a multi-label **TF-IDF + Logistic Regression** model trained on the `alzoubi36/opp_115` dataset (12 privacy categories, **0.76 Micro F1 / 0.71 Macro F1**). The trained weights are exported from scikit-learn to `model.json` and scored directly in JavaScript (`predict.js`), so the policy text never leaves your device.

## Live Demo & Download

- **Playable demo:** https://kishan-snn.github.io/IAgreeNot/demo/
- **Direct extension download:** https://github.com/kishan-snn/IAgreeNot/releases/latest/download/IAgreeNot-v1.0.0.zip

## Live Demo on a actual site
I used this (https://data.org/privacy-policy/) for testing it on a real site.

<img width="959" height="527" alt="image" src="https://github.com/user-attachments/assets/558893d7-c209-409a-abe7-c5c16d1c9156" />

 And this is just a screenshot from the Demo site.
 
 <img width="959" height="527" alt="image" src="https://github.com/user-attachments/assets/feec3ee6-4e86-41fc-a671-1b9d1b786624" />

## How to install the extension (Chrome / Edge / Brave)

1. Download `IAgreeNot-v1.0.zip` from the link above and unzip it.
2. Open `chrome://extensions` (or `edge://extensions`) and turn **Developer mode** on.
3. Click **Load unpacked** and select the unzipped folder.
4. Open any privacy policy page matching paragraphs highlight automatically with the detected categories and confidence scores on hover.

## How it works

1. **`ml/`** — Python scripts to explore `opp_115`, train the balanced TF-IDF (`ngram_range=(1, 3)`) + One-vs-Rest Logistic Regression baseline, and export the model weights to JSON.
2. **`extension/`** — Classic Manifestation v3 for browser to detect extension. It has all the files that run the model locally via the weights saved in `model.json`.
3. **`demo/`** — Static GitHub Pages demo reusing the exact same `predict.js` and `model.json` so anyone can test it without installing the extension.

## Known limitations

- **Negation:** Because it's a bag-of-words/n-gram model, a sentence like *"We do not sell your data"* can still get flagged alongside *"We may sell your data"* since both share the same topic words.
- **v1 scope:** Runs on the exported TF-IDF baseline instead of a Transformer (DistilBERT/ONNX is left as a possible future upgrade).

## AI usage

Built the ML pipeline, dataset exploration, baseline tuning, model exporter, and extension integration while learning. Used AI to help debug Python/JS errors, generate the frontend HTML/CSS for the live demo page, but no coding agent has been used it was just general purpose ones.
