function toggleMenu() {

  const menu = document.getElementById("menu-dropdown");

  if (!menu) return;

  menu.style.display =
    menu.style.display === "block"
      ? "none"
      : "block";
}