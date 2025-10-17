from programs.class_app import BankAccount
import pytest

@pytest.fixture
def account():
    return BankAccount(100.0)

def test_initial_balance(account):
    assert account.balance == 100.0

def test_deposit(account):
    account.deposit(50.0)
    assert account.balance == 150.0

def test_withdraw(account):
    account.withdraw(30.0)
    assert account.balance == 70.0

def test_withdraw_insufficient_balance(account):
    with pytest.raises(ValueError, match="Insufficient balance"):
        account.withdraw(200.0)

def test_transfer(account):
    recipient = BankAccount(50.0)
    account.transfer(40.0, recipient)
    assert account.balance == 60.0
    assert recipient.balance == 90.0

def test_transfer_insufficient_balance(account):
    recipient = BankAccount(50.0)
    with pytest.raises(ValueError, match="Insufficient balance"):
        account.transfer(200.0, recipient)

def test_str(account):
    assert str(account) == "Your balance is 100.0"