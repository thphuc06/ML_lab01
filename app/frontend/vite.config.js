import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// /api được chuyển tới backend FastAPI ở cổng 8000
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/api": "http://localhost:8000",
    },
  },
});
