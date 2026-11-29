const assert = require("node:assert/strict");
const test = require("node:test");

test("home page smoke placeholder", () => {
  assert.equal("AI Quant MVP".includes("Quant"), true);
});
