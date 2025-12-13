import pytest
from ..services.authServices import AuthServices

# Test Login
def test_login():
    assert AuthServices.login(
        email='tony@gmail.com',
        password='Password'
    )


# Test Registeration
def test_registeration():
    assert AuthServices.register(
        email='ben@gmail.com',
        firstname='Ben',
        lastname='Eki',
        password='Password'
    )


# Test Transfer
def test_transfer():
    assert BankServices.transfer(
        from_acct = '11223344',
        to_acct='44332211',
        senders_name = 'Tony John',
        recievers_name = 'Ben Eki',
        amount = '1000',
        sort_code = '10-20-01',
        bank_name = 'Revolut Ltd',
    )

# Test Withdrawal
def test_withdrawal():
    assert Bankservices.withdraw(
        amount = '1000',
    )