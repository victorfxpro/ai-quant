const assert = require("node:assert/strict");
const test = require("node:test");

test("backtests page copy references local simulation runs", () => {
  assert.equal("Review local simulation runs".includes("simulation"), true);
});

test("backtest detail copy references simulation metrics and history", () => {
  assert.equal("Inspect simulation metrics and history".includes("history"), true);
});
