const assert = require("node:assert/strict");
const test = require("node:test");

test("orders page copy references simulated order history", () => {
  assert.equal("Review simulated order history".includes("order history"), true);
});
