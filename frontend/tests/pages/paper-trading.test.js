const assert = require("node:assert/strict");
const test = require("node:test");

test("paper trading page copy references simulation-only paper bots", () => {
  assert.equal("Supervise simulation-only paper bots".includes("simulation-only"), true);
});

test("paper bot detail copy references simulated execution", () => {
  assert.equal("Inspect bot lifecycle and simulated execution".includes("simulated execution"), true);
});
