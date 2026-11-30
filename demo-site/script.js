"use strict";

// Progressive enhancement only. All portfolio content is plain HTML.
document.body.classList.add("js");
const menuButton = document.getElementById("menu-toggle");
const navigation = document.getElementById("navigation");
menuButton.hidden = false;

function closeMenu() {
  navigation.classList.remove("is-open");
  menuButton.setAttribute("aria-expanded", "false");
}

menuButton.addEventListener("click", () => {
  const open = menuButton.getAttribute("aria-expanded") !== "true";
  menuButton.setAttribute("aria-expanded", String(open));
  navigation.classList.toggle("is-open", open);
});
navigation.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", closeMenu);
});
document.addEventListener("keydown", (event) => {
  if (
    event.key === "Escape" &&
    menuButton.getAttribute("aria-expanded") === "true"
  ) {
    closeMenu();
    menuButton.focus();
  }
});

const copyButton = document.getElementById("copy-endpoint");
const copyStatus = document.getElementById("copy-status");
copyButton.addEventListener("click", async () => {
  const endpoint = document.getElementById("endpoint").textContent.trim();
  try {
    await navigator.clipboard.writeText(endpoint);
    copyStatus.textContent =
      "Endpoint copied. Start the local MCP server before connecting.";
  } catch {
    copyStatus.textContent =
      "Copy unavailable. Select and copy the endpoint text above.";
  }
});
