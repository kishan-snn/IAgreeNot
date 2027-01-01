// extension/predict.js
let MODEL = null;

async function loadModel() {
  if (MODEL) return MODEL;
  const url =
    typeof chrome !== "undefined" && chrome.runtime?.getURL
      ? chrome.runtime.getURL("model.json")
      : "../extension/model.json";
  const res = await fetch(url);
  MODEL = await res.json();
  return MODEL;
}

// Mirrors scikit-learn's default word tokenization (2+ alphanumeric chars, lowercased)
function tokenize(text) {
  return text.toLowerCase().match(/\b\w\w+\b/g) || [];
}

function buildTfidfVector(text, model) {
  const tokens = tokenize(text);
  const [minN, maxN] = model.ngram_range;
  const counts = new Map();

  for (let n = minN; n <= maxN; n++) {
    for (let i = 0; i <= tokens.length - n; i++) {
      const term = n === 1 ? tokens[i] : tokens.slice(i, i + n).join(" ");
      const idx = model.vocabulary[term];
      if (idx !== undefined) {
        counts.set(idx, (counts.get(idx) || 0) + 1);
      }
    }
  }

  // Multiply term frequency by IDF and apply L2 normalization
  let normSq = 0;
  const vec = new Map();
  for (const [idx, tf] of counts.entries()) {
    const val = tf * model.idf[idx];
    vec.set(idx, val);
    normSq += val * val;
  }

  const norm = Math.sqrt(normSq);
  if (norm > 0) {
    for (const [idx, val] of vec.entries()) {
      vec.set(idx, val / norm);
    }
  }
  return vec;
}

function sigmoid(z) {
  return 1 / (1 + Math.exp(-z));
}

// Returns array of { label, score } above threshold (default 0.65)
async function predictText(text, threshold = 0.65) {
  const model = await loadModel();
  const vec = buildTfidfVector(text, model);
  const results = [];

  for (let i = 0; i < model.estimators.length; i++) {
    const est = model.estimators[i];
    let z = est.intercept;
    for (const [idx, val] of vec.entries()) {
      z += val * est.coef[idx];
    }
    const prob = sigmoid(z);
    if (prob >= threshold) {
      results.push({ label: model.classes[i], score: prob });
    }
  }
  return results;
}