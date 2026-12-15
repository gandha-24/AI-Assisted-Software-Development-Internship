const test = require("node:test");
const assert = require("node:assert/strict");
const {
  intDivMod,
  roundHalf,
  floatSumFormat,
  splitAndTrim,
  unicodeLengthAndReverse,
  sortMixedCaseStrings,
  sortNumbers,
  dateAddAndWeekday,
  objectKeyOrderAndLookup,
  checkTruthiness,
  bigFactorial,
} = require("./app");

test("floor division and banker rounding match Python", () => {
  assert.deepEqual(intDivMod(-7, 3), { quotient: -3, remainder: 2 });
  assert.equal(roundHalf(2.5), 2);
  assert.equal(roundHalf(3.5), 4);
  assert.deepEqual(floatSumFormat(0.1, 0.2), { formatted: "0.30", rounded2: 0.3 });
});

test("string splitting, unicode reversal, and sorting match Python", () => {
  assert.deepEqual(splitAndTrim("  alpha   beta\tgamma  "), ["alpha", "beta", "gamma"]);
  assert.deepEqual(splitAndTrim("   "), []);
  assert.deepEqual(unicodeLengthAndReverse("🚀ab"), { length: 3, reversed: "ba🚀" });
  assert.deepEqual(sortMixedCaseStrings(["banana", "Apple", "cherry"]), ["Apple", "banana", "cherry"]);
  assert.deepEqual(sortNumbers([10, 2, -5, 1, 20]), [-5, 1, 2, 10, 20]);
});

test("dates, Map key order, truthiness, and BigInt factorial match Python", () => {
  assert.deepEqual(dateAddAndWeekday("2026-03-08", 2), { date: "2026-03-10", weekday: "Tuesday" });
  assert.deepEqual(
    objectKeyOrderAndLookup([["2", "two"], ["1", "one"], ["x", "ex"]], "1"),
    { keys: ["2", "1", "x"], found: "one" }
  );
  assert.equal(checkTruthiness([]), false);
  assert.equal(checkTruthiness({}), false);
  assert.equal(checkTruthiness("0"), true);
  assert.equal(bigFactorial(25), "15511210043330985984000000");
  assert.throws(() => intDivMod(5, 0), /zero/);
});
