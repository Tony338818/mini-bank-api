import pytest
from decimal import Decimal

from app.services.authServices import AuthServices
from app.services.bankingServices import BankService
from app.services.dbServices import hashMethod

from app.models.db_model import User, Accounts, Transactions, session
from app.models.user_model import UserIn


@pytest.fixture
def setup_users_and_accounts():
    """
    Creates:
    - One sender user + account
    - One receiver user + account
    Clears DB before each test
    """

    # Clean DB
    session.query(Transactions).delete()
    session.query(Accounts).delete()
    session.query(User).delete()
    session.commit()

    # Sender
    sender = User(
        email="tony@gmail.com",
        firstname="Tony",
        lastname="John",
        password=hashMethod("Password")
    )
    session.add(sender)
    session.flush()

    sender_account = Accounts(
        user_id=sender.id,
        account_number=11223344,
        account_type="Checking",
        balance=Decimal("2000"),
        pin=hashMethod("1234")
    )
    session.add(sender_account)

    # Receiver
    receiver = User(
        email="ben@gmail.com",
        firstname="Ben",
        lastname="Eki",
        password=hashMethod("Password")
    )
    session.add(receiver)
    session.flush()

    receiver_account = Accounts(
        user_id=receiver.id,
        account_number=44332211,
        account_type="Checking",
        balance=Decimal("500"),
        pin=hashMethod("8888")
    )
    session.add(receiver_account)

    session.commit()

    return sender, sender_account, receiver, receiver_account



# AUTH TESTS

def test_registration_success():
    user_data = User(
        email="newuser@gmail.com",
        firstname="New",
        lastname="User",
        password="Password"
    )

    created_user = AuthServices.register(user_data)

    assert created_user is not None
    assert created_user.email == "newuser@gmail.com"


def test_login_success(setup_users_and_accounts):
    payload = UserIn(
        email="tony@gmail.com",
        password="Password"
    )

    user, token, account = AuthServices.login(payload.email, payload.password)

    assert user is not None
    assert token is not None
    assert account is not None


def test_login_wrong_password(setup_users_and_accounts):
    payload = UserIn(
        email="tony@gmail.com",
        password="WrongPassword"
    )

    user, token, message = AuthServices.login(payload.email, payload.password)

    assert user is None
    assert token is None
    assert message == "Invalid password"


# BANKING TESTS

def test_check_balance_success(setup_users_and_accounts):
    sender, sender_acct, _, _ = setup_users_and_accounts

    balance = BankService.CheckBalance(
        account_number=sender_acct.account_number,
        account_name="Tony John",
        pin="1234"
    )

    assert balance == Decimal("2000")


def test_check_balance_wrong_pin(setup_users_and_accounts):
    sender, sender_acct, _, _ = setup_users_and_accounts

    result = BankService.CheckBalance(
        account_number=sender_acct.account_number,
        account_name="Tony John",
        pin="0000"
    )

    assert result == "invalid Pin"


def test_transfer_success(setup_users_and_accounts):
    sender, sender_acct, receiver, receiver_acct = setup_users_and_accounts

    result = BankService.Transfer(
        sender_acct=sender_acct.account_number,
        recipient_acct=receiver_acct.account_number,
        amount="1000",
        pin="1234",
        desc="Test transfer"
    )

    updated_sender = session.query(Accounts).filter_by(
        account_number=sender_acct.account_number
    ).first()

    updated_receiver = session.query(Accounts).filter_by(
        account_number=receiver_acct.account_number
    ).first()

    assert "Successfully transferred" in result
    assert updated_sender.balance == Decimal("1000")
    assert updated_receiver.balance == Decimal("1500")


def test_transfer_insufficient_funds(setup_users_and_accounts):
    sender, sender_acct, receiver, receiver_acct = setup_users_and_accounts

    result = BankService.Transfer(
        sender_acct=sender_acct.account_number,
        recipient_acct=receiver_acct.account_number,
        amount="5000",
        pin="1234"
    )

    assert result == "Insufficient balance"


def test_withdrawal_success(setup_users_and_accounts):
    sender, sender_acct, _, _ = setup_users_and_accounts

    result = BankService.Withdraw(
        user_id=sender.id,
        amount="500",
        pin="1234"
    )

    updated = session.query(Accounts).filter_by(
        account_number=sender_acct.account_number
    ).first()

    assert "Withdrawal successful" in result
    assert updated.balance == Decimal("1500")


def test_withdrawal_wrong_pin(setup_users_and_accounts):
    sender, sender_acct, _, _ = setup_users_and_accounts

    result = BankService.Withdraw(
        user_id=sender.id,
        amount="200",
        pin="0000"
    )

    assert result == "Return that card to the owner!"
