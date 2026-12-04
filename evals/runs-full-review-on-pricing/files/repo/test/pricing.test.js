import { test } from "node:test";
import assert from "node:assert";
import { discountFor, finalPrice } from "../src/pricing.js";

test("discount", () => {
  assert.ok(discountFor({ total: 800 }) > 0);
});

test("prices", () => {
  for (const total of [100, 200, 800]) {
    if (total > 500) {
      assert.ok(finalPrice({ total }) < total);
    } else {
      assert.equal(finalPrice({ total }), total);
    }
  }
});
