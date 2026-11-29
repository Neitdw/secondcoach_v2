module.exports = {
      darkMode: "class",
      content: ["./dist/index.html"],
      theme: {
        extend: {
          colors: {
            "inverse-surface": "#213145",
            "surface-variant": "#e2e8f0",
            "tertiary": "#00652b",
            "outline-variant": "#e2e8f0",
            "on-primary-container": "#ffffff",
            "primary": "#15803d",
            "secondary-container": "#f1f5f9",
            "inverse-primary": "#79db8d",
            "on-secondary": "#ffffff",
            "surface-container-low": "#f8fafc",
            "inverse-on-surface": "#eaf1ff",
            "surface-container-high": "#e2e8f0",
            "on-error": "#ffffff",
            "error": "#b91c1c",
            "on-secondary-container": "#334155",
            "tertiary-container": "#15803d",
            "on-tertiary-container": "#ffffff",
            "on-surface-variant": "#475569",
            "surface-bright": "#ffffff",
            "surface-tint": "#15803d",
            "on-error-container": "#7f1d1d",
            "surface-dim": "#cbd5e1",
            "error-container": "#fee2e2",
            "surface-container": "#f1f5f9",
            "on-surface": "#0f172a",
            "background": "#ffffff",
            "on-primary": "#ffffff",
            "surface-container-lowest": "#ffffff",
            "secondary": "#475569",
            "on-tertiary": "#ffffff",
            "on-background": "#0f172a",
            "surface": "#ffffff",
            "primary-container": "#15803d",
            "outline": "#94a3b8",
            "surface-container-highest": "#cbd5e1"
          },
          borderRadius: {
            "DEFAULT": "0.5rem",
            "lg": "0.75rem",
            "xl": "1rem",
            "full": "9999px"
          },
          spacing: {
            "gutter-desktop": "1.5rem",
            "margin": "1.5rem",
            "gutter": "1.25rem",
            "space-2xl": "3rem",
            "space-md": "1rem",
            "margin-desktop": "2.5rem",
            "space-sm": "0.5rem",
            "space-lg": "1.5rem",
            "space-xs": "0.25rem",
            "space-xl": "2.25rem",
            "margin-lg": "4rem"
          },
          fontFamily: {
            "headline-lg": ["Space Grotesk", "sans-serif"],
            "headline-xl": ["Space Grotesk", "sans-serif"],
            "headline-md": ["Space Grotesk", "sans-serif"],
            "headline-sm": ["Space Grotesk", "sans-serif"],
            "body-lg": ["Hanken Grotesk", "sans-serif"],
            "body-md": ["Hanken Grotesk", "sans-serif"],
            "body-sm": ["Hanken Grotesk", "sans-serif"],
            "label-lg": ["Space Grotesk", "sans-serif"],
            "label-md": ["JetBrains Mono", "monospace"],
            "label-sm": ["JetBrains Mono", "monospace"]
          }
        }
      },
  plugins: [require("@tailwindcss/forms"), require("@tailwindcss/container-queries")]
};
