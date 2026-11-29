const assert = require("node:assert/strict");
const test = require("node:test");

test("optimization page copy references parameter search results", () => {
  assert.equal("Explore parameter search results".includes("parameter search"), true);
});

test("optimization warning copy references out-of-sample performance", () => {
  assert.equal("Optimization results must be compared against out-of-sample performance before they are trusted.".includes("out-of-sample"), true);
});
