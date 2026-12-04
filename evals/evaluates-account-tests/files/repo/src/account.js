export class Account {
  constructor(balance = 0) {
    this._balance = balance;
    this._history = [];
  }

  get balance() {
    return this._balance;
  }

  deposit(amount) {
    if (amount <= 0) throw new RangeError("deposit must be positive");
    this._balance += amount;
    this._history.push({ type: "deposit", amount });
  }

  withdraw(amount) {
    if (amount <= 0) throw new RangeError("withdrawal must be positive");
    if (amount > this._balance) throw new Error("insufficient funds");
    this._balance -= amount;
    this._history.push({ type: "withdraw", amount });
    return this._balance;
  }

  fee(amount) {
    return amount >= 1000 ? 0 : 2.5;
  }
}
