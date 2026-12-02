class BankAccount:
    """Клас банківського рахунку."""

    def __init__(self, owner, balance=0):
        """Відкриває рахунок із перевіркою початкового балансу."""
        if not owner or balance < 0:
            raise ValueError("Некоректні дані рахунку")
        self.owner = owner
        self._balance = balance
        self._ops = []

    @property
    def balance(self):
        """Повертає поточний баланс (лише для читання)."""
        return self._balance

    def deposit(self, amount):
        """Поповнює рахунок на суму amount."""
        if amount <= 0:
            raise ValueError("Сума поповнення має бути додатною")
        self._balance = self._balance + amount
        self._ops.append(f"+{amount}")

    def withdraw(self, amount):
        """Знімає кошти з перевіркою достатності балансу."""
        if amount <= 0:
            raise ValueError("Сума зняття має бути додатною")
        if amount > self._balance:
            raise ValueError("Недостатньо коштів на рахунку")
        self._balance = self._balance - amount
        self._ops.append(f"-{amount}")

    def history(self):
        """Повертає список усіх операцій."""
        return list(self._ops)

    def __str__(self):
        """Зрозумілий вивід рахунку."""
        return f"Рахунок {self.owner}: {self._balance} грн"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"BankAccount({self.owner!r}, {self._balance})"


if __name__ == "__main__":
    acc = BankAccount("Шевченко", 1000)
    acc.deposit(500)
    acc.withdraw(300)
    print(acc, "| історія:", acc.history())
    assert acc.balance == 1200
    assert acc.history() == ["+500", "-300"]
    assert len(acc.history()) == 2