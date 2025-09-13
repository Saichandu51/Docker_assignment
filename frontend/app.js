const API_BASE = "http://localhost:5000"; // backend in docker-compose

document.getElementById("assignmentForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);

  const resEl = document.getElementById("result");
  resEl.textContent = "Submitting...";

  try {
    const res = await fetch(`${API_BASE}/submit`, {
      method: "POST",
      body: formData
    });
    const data = await res.json();
    resEl.textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    resEl.textContent = "Error: " + err.message;
  }
});
