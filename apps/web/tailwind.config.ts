import type { Config } from "tailwindcss";

const config: Config = {
    content: [
        "./app/**/*.{js,ts,jsx,tsx,mdx}",
    ],
    theme: {
        extend: {
            colors: {
                primary: "#0052cc",
                secondary: "#172b4d",
            },
        },
    },
    plugins: [],
};
export default config;
