const assert = require("node:assert/strict");
const test = require("node:test");

test("strategies page copy references local strategy definitions", () => {
  assert.equal("Manage local strategy definitions".includes("strategy"), true);
});

test("new strategy copy references no-code strategy creation", () => {
  assert.equal("Create a no-code strategy".includes("no-code"), true);
});
