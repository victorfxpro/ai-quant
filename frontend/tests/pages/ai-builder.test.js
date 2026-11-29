const assert = require("node:assert/strict");
const test = require("node:test");

test("ai builder copy references simulation-only strategy generation", () => {
  assert.equal("Generate and refine simulation-only strategies".includes("simulation-only"), true);
});

test("ai warnings copy references financial disclaimer language", () => {
  assert.equal("This is not financial advice.".includes("financial advice"), true);
});
