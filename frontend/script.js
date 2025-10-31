const form = document.getElementById("campaignForm");
const output = document.getElementById("output");
const resultDiv = document.getElementById("result");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  output.innerHTML = "<p>⏳ Generating campaign assets...</p>";
  resultDiv.classList.remove("hidden");

  const data = {
    campaign_name: document.getElementById("campaign_name").value,
    product_name: document.getElementById("product_name").value,
    target_audience: document.getElementById("target_audience").value,
    tone: document.getElementById("tone").value,
    goals: document.getElementById("goals").value,
  };

  try {
    const response = await fetch("http://127.0.0.1:8000/campaign/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      const errorText = await response.text();
      output.innerHTML = `<p style="color:red;">❌ Error: ${errorText}</p>`;
      return;
    }

    const result = await response.json();
    displayResult(result);
  } catch (err) {
    output.innerHTML = `<p style="color:red;">⚠️ Failed to connect to API</p>`;
  }
});

function displayResult(result) {
  output.innerHTML = `
    <div class="ad-card">
      <h3>🧩 Campaign Name:</h3>
      <p>${result.campaign_name}</p>
    </div>

    <h3>📝 Ad Copy Variations:</h3>
    ${result.ad_copy_variations
      .map(copy => `<div class="ad-card"><p>${copy}</p></div>`)
      .join("")}

    <h3>🎨 Image Prompts:</h3>
    ${result.image_prompts
      .map(prompt => `<div class="ad-card"><p>${prompt}</p></div>`)
      .join("")}

    <h3>📊 A/B Test Recommendation:</h3>
    <div class="ad-card">${result.ab_test_recommendation}</div>
  `;
}
