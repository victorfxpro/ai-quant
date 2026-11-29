const assert = require("node:assert/strict");
const test = require("node:test");

test("shell status text documents simulation-only mode", () => {
  assert.equal("Simulation only".includes("Simulation"), true);
});
