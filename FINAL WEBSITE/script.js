// Accordion (only runs if accordion exists on the page)
const accordionButtons = document.querySelectorAll(".accordion-button");

accordionButtons.forEach((button) => {
  button.addEventListener("click", () => {
    const content = button.nextElementSibling;

    // close others
    accordionButtons.forEach((btn) => {
      const otherContent = btn.nextElementSibling;
      if (btn !== button) {
        btn.classList.remove("active");
        otherContent.style.maxHeight = null;
      }
    });

    button.classList.toggle("active");
    if (content.style.maxHeight) {
      content.style.maxHeight = null;
    } else {
      content.style.maxHeight = content.scrollHeight + "px";
    }
  });
});

// =====================
// SEARCH FUNCTIONALITY
// =====================
const searchInput = document.querySelector(".search");

if (searchInput) {
  // Create a "no results" message and insert after each game-grid
  document.querySelectorAll(".game-grid").forEach((grid) => {
    const msg = document.createElement("p");
    msg.className = "no-results-msg";
    msg.textContent = "No games found. Try a different search!";
    msg.style.display = "none";
    grid.insertAdjacentElement("afterend", msg);
  });

  searchInput.addEventListener("input", () => {
    const query = searchInput.value.trim().toLowerCase();

    document.querySelectorAll(".game-grid").forEach((grid) => {
      const cards = grid.querySelectorAll(".game-card");
      let visibleCount = 0;

      cards.forEach((card) => {
        const name = card.querySelector("p")?.textContent.toLowerCase() || "";
        const matches = query === "" || name.includes(query);
        card.style.display = matches ? "" : "none";
        if (matches) visibleCount++;
      });

      // Show/hide no-results message
      const msg = grid.nextElementSibling;
      if (msg && msg.classList.contains("no-results-msg")) {
        msg.style.display = visibleCount === 0 && query !== "" ? "block" : "none";
      }
    });
  });
}


// Accessibility widget
const body = document.body;
const htmlEl = document.documentElement;
const toggleContrastBtn = document.getElementById("toggle-contrast");
const increaseFontBtn = document.getElementById("increase-font");
const decreaseFontBtn = document.getElementById("decrease-font");
const zoomInBtn = document.getElementById("zoom-in");
const zoomOutBtn = document.getElementById("zoom-out");

// High contrast
if (toggleContrastBtn) {
  toggleContrastBtn.addEventListener("click", () => {
    body.classList.toggle("high-contrast");
    const isActive = body.classList.contains("high-contrast");
    toggleContrastBtn.setAttribute("aria-pressed", String(isActive));
    toggleContrastBtn.classList.toggle("active", isActive);
  });
}

// Font size — targets html element so all rem/em units scale with it
if (increaseFontBtn) {
  increaseFontBtn.addEventListener("click", () => {
    const currentSize = parseFloat(window.getComputedStyle(htmlEl).fontSize);
    htmlEl.style.fontSize = Math.min(currentSize + 2, 30) + "px";
  });
}

if (decreaseFontBtn) {
  decreaseFontBtn.addEventListener("click", () => {
    const currentSize = parseFloat(window.getComputedStyle(htmlEl).fontSize);
    htmlEl.style.fontSize = Math.max(currentSize - 2, 10) + "px";
  });
}

// Zoom in/out
let currentZoom = 1;

if (zoomInBtn) {
  zoomInBtn.addEventListener("click", () => {
    currentZoom = Math.min(+(currentZoom + 0.1).toFixed(1), 2);
    document.body.style.zoom = currentZoom;
  });
}

if (zoomOutBtn) {
  zoomOutBtn.addEventListener("click", () => {
    currentZoom = Math.max(+(currentZoom - 0.1).toFixed(1), 0.5);
    document.body.style.zoom = currentZoom;
  });
}


const modal = document.getElementById("image-modal");
const modalImg = document.getElementById("modal-image");
const modalCaption = document.getElementById("modal-caption");
const modalCloseBtn = document.querySelector(".modal-close");

function openModal(src, alt) {
  if (!modal || !modalImg) return;

  modal.classList.add("show");
  modal.setAttribute("aria-hidden", "false");
  modalImg.src = src;
  modalImg.alt = alt || "Image preview";
  if (modalCaption) modalCaption.textContent = alt || "";
  document.body.style.overflow = "hidden"; // stop background scroll
}

function closeModal() {
  if (!modal) return;

  modal.classList.remove("show");
  modal.setAttribute("aria-hidden", "true");
  if (modalImg) modalImg.src = "";
  if (modalCaption) modalCaption.textContent = "";
  document.body.style.overflow = "";
}

document.querySelectorAll(".modal-img").forEach((img) => {
  img.addEventListener("click", () => openModal(img.src, img.alt));
});

// Close button
if (modalCloseBtn) modalCloseBtn.addEventListener("click", closeModal);

// Close if you click outside the modal content
if (modal) {
  modal.addEventListener("click", (e) => {
    if (e.target === modal) closeModal();
  });
}

// Close with ESC
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && modal && modal.classList.contains("show")) {
    closeModal();
  }
});
