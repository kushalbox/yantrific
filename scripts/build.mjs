// Copies the static site into dist/ for Vercel. No dependencies.
import { cpSync, rmSync } from "node:fs";
rmSync("dist", { recursive: true, force: true });
cpSync("site", "dist", { recursive: true });
console.log("Copied site/ → dist/");
