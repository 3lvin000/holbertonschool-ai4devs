const assert = require("assert");

function sumPrices(items) {
  let total = 0;
  for (const item of items) {
    total += Number(item.price);
  }
  return total;
}

const cart = [
  { name: "Book", price: "12.50" },
  { name: "Pen", price: "1.20" },
  { name: "Bag", price: "30" },
];

assert.strictEqual(typeof sumPrices(cart), "number");
assert.ok(Math.abs(sumPrices(cart) - 43.7) < 1e-9);
assert.strictEqual(sumPrices([]), 0);
console.log(sumPrices(cart).toFixed(2)); // expected: 43.70
