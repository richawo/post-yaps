import { defineConfig } from "@hey-api/openapi-ts";

// Input is the committed contract, refreshed by scripts/generate.ts.
export default defineConfig({
  input: "../openapi.json",
  output: { path: "src/generated", importFileExtension: ".js" },
});
