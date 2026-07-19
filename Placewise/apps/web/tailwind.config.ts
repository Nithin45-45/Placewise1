import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}"
  ],
  theme: {
    extend: {
      colors: {
        ink: "#07111f",
        panel: "#0b1f38",
        line: "#1b3b67",
        brand: {
          DEFAULT: "#1f7cff",
          soft: "#67a4ff",
          glow: "#9fd0ff"
        },
        accent: "#17c4ff",
        success: "#26d7a5",
        warning: "#f9c449"
      },
      boxShadow: {
        panel: "0 25px 60px rgba(6, 17, 31, 0.45)"
      },
      backgroundImage: {
        hero: "radial-gradient(circle at top, rgba(31,124,255,0.24), transparent 45%), linear-gradient(180deg, #0a1528 0%, #040b15 100%)"
      },
      keyframes: {
        float: {
          "0%, 100%": { transform: "translateY(0px)" },
          "50%": { transform: "translateY(-8px)" }
        },
        pulseSoft: {
          "0%, 100%": { opacity: "0.7" },
          "50%": { opacity: "1" }
        },
        riseIn: {
          "0%": { opacity: "0", transform: "translateY(12px)" },
          "100%": { opacity: "1", transform: "translateY(0)" }
        }
      },
      animation: {
        float: "float 6s ease-in-out infinite",
        "pulse-soft": "pulseSoft 2.4s ease-in-out infinite",
        "rise-in": "riseIn 0.6s ease-out forwards"
      }
    }
  },
  plugins: []
};

export default config;

