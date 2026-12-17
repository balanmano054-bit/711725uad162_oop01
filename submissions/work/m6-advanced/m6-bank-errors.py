class BankError(Exception):
    pass


class InsufficientFunds(BankError):
    def __init__(self, needed, available):
        self.needed = needed
        self.available = available
        super().__init__(f"need {needed}, have {available}")


class AccountFrozen(BankError):
    pass


class Account:
    def __init__(self, balance, frozen=False):
        self.balance = balance
        self.frozen = frozen

    def withdraw(self, amount):
        if self.frozen:
            raise AccountFrozen("account is frozen")
        if amount > self.balance:
            raise InsufficientFunds(amount, self.balance)
        self.balance -= amount
        return self.balance


a = Account(200)
try:
    a.withdraw(500)
except InsufficientFunds as e:
    print(f"Refused: {e}")
    print(f"{e.needed - e.available} short")

b = Account(1000, frozen=True)
try:
    b.withdraw(100)
except BankError as e:
    print(f"{type(e).__name__} - {e}")