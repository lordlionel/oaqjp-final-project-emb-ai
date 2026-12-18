const runButton = document.getElementById("runButton");
const output = document.getElementById("system_response");

runButton.addEventListener("click", async () => {
  const text = document.getElementById("textToAnalyze").value;
  output.className = "";
  output.textContent = "Analyzing...";
  try {
    const response = await fetch(
      "/emotionDetector?textToAnalyze=" + encodeURIComponent(text)
    );
    output.textContent = await response.text();
    if (!response.ok) { output.className = "error"; }
  } catch (err) {
    output.className = "error";
    output.textContent = "Network error. Please try again.";
  }
});
