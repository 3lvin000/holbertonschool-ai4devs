function sumPrices(items) {
  let total = 0;
  for (const item of items) {
    total += item.price;
  }
  return total;
}

const cart = [
  { name: "Book", price: "12.50" },
  { name: "Pen", price: "1.20" },
  { name: "Bag", price: "30" },
];

console.log(sumPrices(cart)); // expected: 43.7
