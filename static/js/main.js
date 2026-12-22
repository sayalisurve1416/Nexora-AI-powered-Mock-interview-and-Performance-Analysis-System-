
document.addEventListener("DOMContentLoaded", function () {
    let themeButton = document.getElementById("theme-toggle");

    if (!themeButton) {
        themeButton = document.createElement("button");
        themeButton.id = "theme-toggle";
        themeButton.type = "button";
        document.body.appendChild(themeButton);
    }

    Object.assign(themeButton.style, {
        position: "fixed",
        top: "20px",
        right: "24px",
        width: "auto",
        margin: "0",
        padding: "10px 14px",
        borderRadius: "8px",
        cursor: "pointer",
        zIndex: "9999"
    });

    function applyTheme(theme) {
        const isLight = theme === "light";

        document.body.classList.toggle("light-mode", isLight);
        document.body.classList.toggle("dark-mode", !isLight);

        themeButton.textContent = isLight
            ? "🌙 Dark Mode"
            : "☀️ Light Mode";

        localStorage.setItem("nexora-theme", theme);
    }

    applyTheme(localStorage.getItem("nexora-theme") || "dark");

    themeButton.addEventListener("click", function () {
        const isLight =
            document.body.classList.contains("light-mode");

        applyTheme(isLight ? "dark" : "light");
    });
});
