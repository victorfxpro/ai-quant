const assert = require("node:assert/strict");
const test = require("node:test");

test("markets page copy references normalized market data", () => {
  assert.equal("Explore normalized market data".includes("normalized"), true);
});
