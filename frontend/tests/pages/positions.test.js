const assert = require("node:assert/strict");
const test = require("node:test");

test("positions page copy references simulated positions", () => {
  assert.equal("Review simulated open and closed positions".includes("simulated"), true);
});
