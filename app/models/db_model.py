from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, func, ForeignKey, Float, inspect, Numeric
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base

# Connect to the sqlite file based DB
engine = create_engine('sqlite:///./bankapp.db')

# Create a DB session i.e make a call to the DB
Session = sessionmaker(bind=engine)
# start a conversation with the database
session = Session()


# Defining the template for my tables
Base = declarative_base()

# Creating a table
class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(50), unique=True, nullable=False)
    firstname = Column(String(50), nullable=False)
    lastname = Column(String(50), nullable=False)
    password = Column(Text, nullable=False)
    createdAt = Column(DateTime, default=func.now(), nullable=False)

    # relationship between the User and Accounts class
    # Accounts is the class name and user is the column on which the relationship happens
    accounts = relationship('Accounts', back_populates='user', cascade="all, delete-orphan")

class Accounts(Base):
    __tablename__ = 'accounts'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    account_number = Column(String(8), nullable=False, unique=True, index=True)
    account_type = Column(String(50), nullable=False)
    balance = Column(Numeric(15, 2), default=0.00)
    pin = Column(String(255), nullable=False)
    createdAt = Column(DateTime, default=func.now())

    # relationship between User & Accounts
    user = relationship('User', back_populates="accounts")

    # relationship between Accounts & Transactions
    sent_transactions = relationship(
        'Transactions',
        foreign_keys='Transactions.source_acct_id',
        back_populates='source_account'
    )
    received_transactions = relationship(
        'Transactions',
        foreign_keys='Transactions.destination_acct_id',
        back_populates='destination_account'
    )

    
class Transactions(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True, index=True)
    source_acct_id = Column(Integer, ForeignKey('accounts.id'))
    destination_acct_id= Column(Integer, ForeignKey('accounts.id'))
    amount = Column(Numeric(15, 2), nullable=False)
    t_type = Column(String(20), nullable=False)
    description = Column(Text)
    created_At = Column(DateTime, default=func.now())
    status = Column(String, nullable=False)

    source_account = relationship('Accounts',foreign_keys=[source_acct_id] ,back_populates='sent_transactions')
    destination_account = relationship('Accounts', foreign_keys=[destination_acct_id], back_populates='received_transactions')



# Creating all table files
Base.metadata.create_all(bind=engine)
# Drop all tables 
# Base.metadata.drop_all(engine) 


# # Inspecting the table Data
# inspector = inspect(engine)

# # # # Get all table names
# print("Tables:", inspector.get_table_names())

# # # # Get columns for a specific table
# columns = inspector.get_columns('users')
# for column in columns:
#     print(f"Column: {column['name']}, Type: {column['type']}, Nullable: {column['nullable']}")
