document.addEventListener("DOMContentLoaded", () => {
  const gestureEl = document.getElementById("gesture-text");
  const sentenceEl = document.getElementById("sentence-text");
  const resetBtn = document.getElementById("reset-btn");

  async function fetchStatus() {
    try {
      const response = await fetch("/status");
      if (!response.ok) {
        return;
      }
      const data = await response.json();

      if (gestureEl) {
        gestureEl.textContent =
          data.current_text && data.current_text.trim().length > 0
            ? data.current_text
            : "Waiting for hand...";
      }

      if (sentenceEl) {
        sentenceEl.textContent = data.sentence || "";
      }
    } catch (err) {
      // In a simple demo app we silently ignore errors.
    }
  }

  async function resetSentence() {
    try {
      const response = await fetch("/reset_sentence", {
        method: "POST",
      });
      if (response.ok && sentenceEl) {
        sentenceEl.textContent = "";
      }
    } catch (err) {
      // Ignore errors in this simple prototype.
    }
  }

  if (resetBtn) {
    resetBtn.addEventListener("click", resetSentence);
  }

  // Poll backend status periodically to keep UI in sync.
  fetchStatus();
  setInterval(fetchStatus, 500);
});

