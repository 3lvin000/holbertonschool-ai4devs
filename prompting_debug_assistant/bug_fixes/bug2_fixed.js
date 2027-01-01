const assert = require("assert");

function calculateAverage(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  let total = 0;
  for (let i = 0; i < numbers.length; i++) {
    total += numbers[i];
  }
  return total / numbers.length;
}

function printReport(name, scores) {
  const avg = calculateAverage(scores);
  console.log(`${name} average: ${avg.toFixed(2)}`);
}

assert.strictEqual(calculateAverage([80, 90, 100]), 90);
assert.strictEqual(calculateAverage([]), 0);

printReport("Aysel", [80, 90, 100]);
printReport("Kamran", []);
