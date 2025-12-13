from ..services import dbServices
from ..models.db_model import Accounts, session, Transactions
from sqlalchemy.exc import SQLAlchemyError
from decimal import Decimal

class BankService():
    # Helper methods 
    @staticmethod
    def get_account_by_number(account_number):
       return session.query(Accounts).filter_by(account_number=account_number).with_for_update().first()
    
    @staticmethod
    def name_organizer(account, fullname):
        first, last = fullname.strip().split(' ')
        return account.user.firstname == first and account.user.lastname == last
    


# ======================================================================================================================= #
# ======================================================== Deposit ====================================================== #
# ======================================================================================================================= #
    
    # Deposit money
    def Deposit(account_number, account_name, amount):
        try:
            amount_dec = Decimal(amount)
            if amount_dec <= 0:
                return "Amount must be positive"
        except:
            return "Invalid amount format"

        acct = BankService.get_account_by_number(account_number = account_number)

        if not acct:
            return "Invalid Account"

        if not BankService.name_organizer(acct, account_name):
            return "Name doesn't match"

        try:
            acct.balance += amount_dec

            trans = Transactions(
                source_acct_id=None,
                destination_acct_id=acct.id,
                amount=amount_dec,
                t_type="DEPOSIT",
                description=f"Deposit of {amount_dec}",
                status=True
            )

            session.add(trans)
            session.commit()

            print(f"Deposited {amount_dec}. New balance: {acct.balance}")
            return f"Deposited {amount_dec}. New balance: {acct.balance}"

        except SQLAlchemyError as e:
            session.rollback()
            print(f"Deposit failed (rolled back): {e}")
            return "Deposit failed. Please try again."

        except Exception as e:
            session.rollback()
            print(f"Unexpected error: {e}")
            return "Transaction failed. Contact support."



# ======================================================================================================================= #
# ===================================================== Check Balance =================================================== #
# ======================================================================================================================= #
    def CheckBalance(account_number, account_name, pin):
        acct = BankService.get_account_by_number(account_number)

        if not acct:
            return 'No account found'
        if not BankService.name_organizer(acct, account_name):
            return 'Name doesn\'t match'
        if not acct.pin == dbServices.hashMethod(pin):
            return 'invalid Pin'
        
        print('Bank Balance: ', acct.balance)
        return acct.balance



# ======================================================================================================================= #
# ===================================================== Transfer Money ================================================== #
# ======================================================================================================================= #
    def Transfer(sender_acct, recipient_acct, amount, pin , desc=''):
        try:
            amount = Decimal(amount)
            if amount <= 0:
                return "Amount must be greater than zero."
        except (TypeError, ValueError, Decimal.InvalidOperation):
            return "Invalid amount."

        # Fetch accounts
        sender = BankService.get_account_by_number(sender_acct)
        receiver = BankService.get_account_by_number(recipient_acct)

        if not sender or not receiver:
            return "One or both accounts not found."

        if sender_acct == recipient_acct:
            return "Cannot transfer to the same account."

        # Critical: PIN verification (this was completely missing!)
        if not sender.pin == dbServices.hashMethod(pin):
            return "Invalid PIN."

        # Check sufficient balance
        if sender.balance < amount:
            return "Insufficient funds."

        # Prevent overdraft more strictly
        if sender.balance - amount < Decimal('0'):
            return "Transaction would overdraw account."

        try:
            # Perform the transfer
            sender.balance -= amount
            receiver.balance += amount

            # Create transaction record
            trans = Transactions(
                source_acct_id=sender.id,
                destination_acct_id=receiver.id,
                amount=amount,
                t_type="TRANSFER",
                description=desc.strip(),
                status = 'successful'
            )
            session.add(trans)
            session.commit()

            return f"Successfully transferred {amount} from {sender_acct} to {recipient_acct}"

        except SQLAlchemyError as e:
            session.rollback()
            # In production, avoid exposing raw DB errors to user
            print(f"Transfer failed (DB error): {e}")  # Log for debugging
            return "Transfer failed due to a system error. Please try again later."

        except Exception as e:
            session.rollback()
            print(f"Unexpected error during transfer: {e}")
            return "An unexpected error occurred. Transfer aborted."



# ======================================================================================================================= #
# ===================================================== Withdraw Money ================================================== #
# ======================================================================================================================= #
    def Withdraw(user_id, amount, pin):
        # Convert amount safely
        try:
            amount_dec = Decimal(str(amount))
            if amount_dec <= 0:
                return "Amount must be positive"
        except:
            return "Invalid amount"

        acct = session.query(Accounts).filter_by(user_id=user_id).with_for_update().first()

        if not acct:
            return "Account not found."

        if acct.pin != dbServices.hashMethod(pin): 
            return 'Return that card to the owner!'

        if acct.balance < amount_dec:
            return "Insufficient funds."

        try:
            acct.balance -= amount_dec

            trans = Transactions(
                source_acct_id=acct.id,
                destination_acct_id=None,
                amount=amount_dec,
                t_type="WITHDRAWAL",
                description=f"Cash withdrawal of {amount_dec}",
                status=True
            )
            session.add(trans)

            session.commit()

            print(f"Withdrawal successful. New balance: {acct.balance}")
            return f"Withdrawal successful. New balance: {acct.balance}"

        except Exception as e:
            session.rollback()
            print(f"Withdrawal failed: {e}")
            return "Withdrawal failed. Please try again."


# ======================================================================================================================= #
# =================================================== Transaction History =============================================== #
# ======================================================================================================================= #

    def History(acct_id):
        transactions = session.query(Transactions).filter(
            (Transactions.source_acct_id == acct_id) | 
            (Transactions.destination_acct_id == acct_id)
        ).order_by(Transactions.created_At.desc()).all()

        if not transactions:
            return "No transactions."

        history = []
        for trans in transactions:
            history.append({
                "type": trans.t_type,
                "amount": trans.amount,
                "from": trans.source_acct_id,
                "to": trans.destination_acct_id,
                "date": trans.created_At,
                "description": trans.description
            })

        return history

