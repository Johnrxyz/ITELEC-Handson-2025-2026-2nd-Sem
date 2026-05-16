from django.db import models

class Account(models.Model):
    name = models.CharField(max_length=255)
    _balance = models.FloatField(default=0.0)

    def display_info(self):
        return f"Account of {self.name} has balance {self._balance}"

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()
        else:
            return "Deposit amount must be positive"

    def withdraw(self, amount):
        if amount <= self._balance and amount > 0:
            self._balance -= amount
            self.save()
        else:
            return "Withdrawal amount must be positive and less than or equal to the balance"

    def get_balance(self):
        return self._balance

    def set_balance(self, amount):
        if amount >= 0:
            self._balance = amount
            self.save()
        else:
            return "Balance cannot be negative"
