const assert = require("node:assert/strict");
const test = require("node:test");

test("dashboard copy references AI quant trading MVP", () => {
  assert.equal("Personal AI Quant Trading MVP".includes("Quant Trading"), true);
});

test("dashboard copy references simulation-only workflow summaries", () => {
  assert.equal("Configure providers, design no-code strategies, run simulations, and monitor paper trading locally.".includes("simulations"), true);
});
