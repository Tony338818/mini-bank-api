import hashlib
from ..models.db_model import User, Accounts, session, Transactions
import random
from ..services.authorization import createToken
from sqlalchemy.exc import SQLAlchemyError, IntegrityError



def hashMethod(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ======================================================================================================================= #
# =========================================== CRUD OPERATIONS TO THE USERS TABLE ======================================== #
# ======================================================================================================================= #

# Creating the data
def createUser(user):
    try:
        new_user = User(
            email=user.email,
            firstname=user.firstname,
            lastname=user.lastname,
            password=hashMethod(user.password)
        )

        session.add(new_user)
        session.flush()

        # NOW id exists
        createAccount(user_id=new_user.id, pin=user.pin)

        session.commit()
        return new_user

    except IntegrityError:
        session.rollback()
        return "Error: Email already registered"
    except Exception as e:
        session.rollback()
        return f"Unexpected error: {e}"



# reading the data
def readUser(email, password):
    user = session.query(User).filter_by(email=email).first()

    if not user:
        return None, None, "Invalid email or password"

    if user.password != hashMethod(password):
        return None, None, "Invalid password"

    token = createToken(user.id, user.firstname)
    account = readAccount(user_id=user.id)

    return user, token, account


# update the data
def updateUsers(user_id, data) :
    try:
        user = session.get(User, user_id)
        if not user:
            return None

        user.email = data.email
        user.firstname = data.firstname
        user.lastname = data.lastname
        user.password = hashMethod(data.password)

        session.commit()
        return user

    except SQLAlchemyError as e:
        session.rollback()
        raise e

# delete the data
def deleteUser(user_id):
    user = session.get(User, user_id)
    if not user:
        return False

    session.delete(user)
    session.commit()
    return True





# ======================================================================================================================= #
# =========================================== CRUD OPERATIONS TO THE ACCOUNTS TABLE ===================================== #
# ======================================================================================================================= #


# generator function
def generateAccountNumber():
    return random.randint(10000000, 99999999)


def createAccount(user_id, pin, account_type='Checking', balance=0.00):
    new_account = Accounts(
        user_id=user_id,
        account_number=generateAccountNumber(),
        account_type=account_type,
        balance=balance,
        pin=hashMethod(pin)
    )

    session.add(new_account)
    session.flush()  # ensure ID assignment
    return new_account



# reading the data
def readAccount(user_id):
    acct = session.query(Accounts).filter_by(user_id = user_id).first()
    if not acct:
        print('There is a problem')
        return 'No account for this user'
    print(acct)
    return acct


# update the data
def updateAccount(account_id, data) :
    acct = session.get(Accounts, account_id)
    if not acct:
        return None

    acct.account_type = data.account_type
    acct.balance = data.balance

    session.commit()
    return acct


def deleteAccount(account_id):
    acct = session.get(Accounts, account_id)
    if not acct:
        return False

    session.delete(acct)
    session.commit()
    return True






# =========================================================================================================================== #
# =========================================== CRUD OPERATIONS TO THE TRANSACTIONS TABLE ===================================== #
# =========================================================================================================================== #

# create transactions
def createTransaction(source_id, destination_id, amount, transaction_type, desc=''):
    try:
        transaction = Transactions(
            source_acct_id=source_id,
            destination_acct_id=destination_id,
            amount=amount,
            t_type=transaction_type,
            description=desc,
        )

        session.add(transaction)
        session.commit()
        session.refresh(transaction)

        return transaction
    
    except SQLAlchemyError as e:
        session.rollback()
        raise e

# Read transactions
def readTransaction(account_id):
    transactions = session.query(Accounts).filter_by(source_acct_id = account_id).all()

    if not transactions:
        return 'No transactions for this account'
    
    return transactions

# Update transactions
def updateTransactionStatus():
    pass
