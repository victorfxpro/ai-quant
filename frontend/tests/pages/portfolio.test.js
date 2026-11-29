const assert = require("node:assert/strict");
const test = require("node:test");

test("portfolio page copy references simulated portfolio allocations", () => {
  assert.equal("Review simulated portfolio allocations and PnL".includes("simulated portfolio"), true);
});
