import { test } from "node:test";
import assert from "node:assert";
import { Account } from "../src/account.js";

const account = new Account(100);

test("works", () => {
  account.deposit(50);
  assert.equal(account._balance === 150, true);
  account.withdraw(30);
  assert.equal(account._history.length === 2, true);
  assert.ok(account.withdraw(20));
});

test("withdraw", () => {
  assert.equal(account.withdraw(10) > 0, true);
});

test("deposit rejects negative amounts", () => {
  const fresh = new Account(10);
  assert.throws(() => fresh.deposit(-5), RangeError);
});

test("big payments have no fee", async () => {
  await new Promise((resolve) => setTimeout(resolve, 1500));
  assert.equal(new Account().fee(5000), 0);
});
