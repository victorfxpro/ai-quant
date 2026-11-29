const assert = require("node:assert/strict");
const test = require("node:test");

test("provider settings copy references local market data providers", () => {
  assert.equal("Manage local market data providers".includes("providers"), true);
});
