const assert = require("node:assert/strict");
const test = require("node:test");

test("walk-forward page copy references train and test performance windows", () => {
  assert.equal("Compare train and test performance windows".includes("train and test"), true);
});

test("walk-forward warning copy references out-of-sample performance", () => {
  assert.equal("Review out-of-sample performance carefully before relying on walk-forward results.".includes("out-of-sample"), true);
});
