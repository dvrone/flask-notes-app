(() => {
    const STORAGE_KEY = "theme";
    const root = document.documentElement;
    const media = window.matchMedia("(prefers-color-scheme: dark)");

    const getStoredTheme = () => {
        try {
            const value = localStorage.getItem(STORAGE_KEY);
            return value === "dark" || value === "light" ? value : null;
        } catch {
            return null; // storage blocked (private mode, etc.)
        }
    };

    const storeTheme = (theme) => {
        try {
            localStorage.setItem(STORAGE_KEY, theme);
        } catch {
            /* ignore: theme still applies for this page view */
        }
    };

    const getSystemTheme = () => (media.matches ? "dark" : "light");
    const getActiveTheme = () => root.getAttribute("data-bs-theme") || getSystemTheme();

    // Sync every toggle button's icon, label, and aria state with the active theme
    const updateToggles = (theme) => {
        const isDark = theme === "dark";
        document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
            btn.setAttribute("aria-pressed", String(isDark));
            btn.setAttribute("aria-label", isDark ? "Switch to light theme" : "Switch to dark theme");
            const icon = btn.querySelector("[data-theme-icon]");
            if (icon) {
                icon.classList.toggle("bi-sun-fill", isDark);
                icon.classList.toggle("bi-moon-stars-fill", !isDark);
            }
        });
    };

    const applyTheme = (theme) => {
        root.setAttribute("data-bs-theme", theme);
        updateToggles(theme);
    };

    document.addEventListener("DOMContentLoaded", () => {
        updateToggles(getActiveTheme());

        document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
            btn.addEventListener("click", () => {
                const next = getActiveTheme() === "dark" ? "light" : "dark";
                storeTheme(next); // an explicit choice now overrides the system preference
                applyTheme(next);
            });
        });
    });

    // Follow OS changes live, but only while the user hasn't chosen explicitly
    media.addEventListener("change", () => {
        if (!getStoredTheme()) {
            applyTheme(getSystemTheme());
        }
    });
})();