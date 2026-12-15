// First-pass JavaScript conversion (naive AI-style translation before fixing language pitfalls).

const fs = require("fs");
const path = require("path");

function intDivMod(a, b) {
  if (!Number.isInteger(a) || !Number.isInteger(b)) {
    throw new Error("a and b must be integers.");
  }
  if (b === 0) {
    throw new Error("Divisor b cannot be zero.");
  }
  const quotient = Math.floor(a / b);
  const remainder = a - quotient * b;
  return { quotient, remainder };
}

function roundHalf(value) {
  if (typeof value !== "number" || !Number.isFinite(value)) {
    throw new Error("value must be a number.");
  }
  // Python round-half-to-even (banker's rounding)
  const floorVal = Math.floor(value);
  const diff = value - floorVal;
  if (Math.abs(diff - 0.5) < 1e-12) {
    return floorVal % 2 === 0 ? floorVal : floorVal + 1;
  }
  return Math.round(value);
}

function floatSumFormat(a, b) {
  if (typeof a !== "number" || typeof b !== "number" || !Number.isFinite(a) || !Number.isFinite(b)) {
    throw new Error("a and b must be numbers.");
  }
  const total = a + b;
  return {
    formatted: total.toFixed(2),
    rounded2: Number(total.toFixed(2)),
  };
}

function splitAndTrim(text, sep = null) {
  if (typeof text !== "string") {
    throw new Error("text must be a string.");
  }
  if (sep === null || sep === undefined) {
    // Pitfall: split(/\s+/) leaves empty strings at leading/trailing whitespace.
    return text.split(/\s+/);
  }
  if (typeof sep !== "string" || sep === "") {
    throw new Error("sep must be a non-empty string or null.");
  }
  return text.split(sep).map((p) => p.trim()).filter((p) => p.length > 0);
}

function unicodeLengthAndReverse(text) {
  if (typeof text !== "string") {
    throw new Error("text must be a string.");
  }
  // Pitfall: .length counts UTF-16 code units and .split("") breaks surrogate pairs like emoji.
  return {
    length: text.length,
    reversed: text.split("").reverse().join(""),
  };
}

function sortMixedCaseStrings(items) {
  if (!Array.isArray(items) || !items.every((x) => typeof x === "string")) {
    throw new Error("items must be a list of strings.");
  }
  return [...items].sort();
}

function sortNumbers(items) {
  if (!Array.isArray(items) || !items.every((x) => typeof x === "number" && Number.isFinite(x))) {
    throw new Error("items must be a list of numbers.");
  }
  // Pitfall: default Array.prototype.sort() converts numbers to strings!
  return [...items].sort();
}

function dateAddAndWeekday(dateStr, days) {
  if (typeof dateStr !== "string" || dateStr.length !== 10 || !Number.isInteger(days)) {
    throw new Error("Invalid date_str or days.");
  }
  const [y, m, d] = dateStr.split("-").map(Number);
  const dt = new Date(y, m - 1, d);
  if (dt.getFullYear() !== y || dt.getMonth() !== m - 1 || dt.getDate() !== d) {
    throw new Error("Invalid calendar date.");
  }
  dt.setDate(dt.getDate() + days);
  const yyyy = dt.getFullYear();
  const mm = String(dt.getMonth() + 1).padStart(2, "0");
  const dd = String(dt.getDate()).padStart(2, "0");
  const weekdays = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  return { date: `${yyyy}-${mm}-${dd}`, weekday: weekdays[dt.getDay()] };
}

function objectKeyOrderAndLookup(pairs, lookupKey) {
  if (!Array.isArray(pairs) || !pairs.every((p) => Array.isArray(p) && p.length === 2 && typeof p[0] === "string")) {
    throw new Error("pairs must be a list of [string_key, value] pairs.");
  }
  if (typeof lookupKey !== "string") {
    throw new Error("lookup_key must be a string.");
  }
  // Pitfall: plain JS objects reorder integer-like string keys ("1", "2") before other keys!
  const obj = {};
  for (const [k, v] of pairs) {
    obj[k] = v;
  }
  return {
    keys: Object.keys(obj),
    found: Object.prototype.hasOwnProperty.call(obj, lookupKey) ? obj[lookupKey] : null,
  };
}

function checkTruthiness(value) {
  // Pitfall: in JS, [] and {} are truthy, unlike Python where empty containers are falsy.
  return Boolean(value);
}

function bigFactorial(n) {
  if (!Number.isInteger(n) || n < 0 || n > 100) {
    throw new Error("n must be an integer between 0 and 100.");
  }
  // Pitfall: Number overflows safe integer precision past 20! (25! loses precision).
  let acc = 1;
  for (let i = 2; i <= n; i++) {
    acc *= i;
  }
  return String(acc);
}

const DISPATCH = {
  int_div_mod: (a) => intDivMod(a.a, a.b),
  round_half: (a) => roundHalf(a.value),
  float_sum_format: (a) => floatSumFormat(a.a, a.b),
  split_and_trim: (a) => splitAndTrim(a.text, a.sep),
  unicode_length_and_reverse: (a) => unicodeLengthAndReverse(a.text),
  sort_mixed_case_strings: (a) => sortMixedCaseStrings(a.items),
  sort_numbers: (a) => sortNumbers(a.items),
  date_add_and_weekday: (a) => dateAddAndWeekday(a.date_str, a.days),
  object_key_order_and_lookup: (a) => objectKeyOrderAndLookup(a.pairs, a.lookup_key),
  check_truthiness: (a) => checkTruthiness(a.value),
  big_factorial: (a) => bigFactorial(a.n),
};

function runCases(cases) {
  return cases.map((c) => {
    try {
      const fn = DISPATCH[c.fn];
      if (!fn) throw new Error(`Unknown function '${c.fn}'.`);
      return { id: c.id, ok: true, result: fn(c.args || {}) };
    } catch (err) {
      return { id: c.id, ok: false, error: err.message };
    }
  });
}

if (require.main === module) {
  const defaultPath = path.resolve(__dirname, "..", "shared", "test_cases.json");
  const casesPath = process.argv[2] ? path.resolve(process.argv[2]) : defaultPath;
  const cases = JSON.parse(fs.readFileSync(casesPath, "utf8"));
  console.log(JSON.stringify(runCases(cases), null, 2));
}

module.exports = {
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
  runCases,
};
