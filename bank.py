# ALAB 356.3
# Author: Eren Kim

"""
Task 1: Defining a Base Class (BankAccount)
Task 2: Subclassing and Inheritance (SavingsAccount)
Task 3: Custom Exception Class (Optional Extension)

Test cases for Tasks 1 & 2: 
    * Successful deposits and withdrawals.
    * Unsuccessful withdrawals (raise exceptions).
"""


class BankAccount:
    ''' Create a base class or superclass called BankAccount. '''

    def __init__(self, account_number: int, owner: str, balance=0):    # Set initial values for an object of base class BankAccount.
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        ''' Deposit only a positive amount to balance. '''
        if amount > 0: 
            self.balance += amount
        elif amount < 0: 
            raise ValueError("Error: Cannot deposit a negative amount")
        return self.balance

    def withdraw(self, amount:float) -> float:
        """ Deduct amount from balance only if amount is less. """
        if amount <= self.balance: 
            self.balance -= amount
        else:
            raise InsufficientFundsError(f"Insufficient funds: Cannot withdraw ${amount} from balance ${self.balance}")
            # raise ValueError("Error: Withdrawal amount cannot be greater than bank balance")
        return self.balance

    def __str__(self) -> str: 
        """ Print out balance details. """        # string representation as output
        return f"Account {self.account_number} - Owner: {self.owner}, Balance: {self.balance: 0.2f}"
# end of BankAccount



class SavingsAccount(BankAccount):     
    ''' Create a subclass of BankAccount called SavingsAccount. '''

    def __init__(self, account_number: int, owner: str, balance: float, interest_rate=0):
        ''' Add new attribute to subclass constructor. '''
        # Let superclass constructor handle original attributes.
        super().__init__(account_number, owner, balance)
        # Handle new attribute. 
        self.interest_rate = interest_rate

    def apply_interest(self):
        ''' Add new method to subclass to update balance with interest. '''
        if self.interest_rate > 0:
            interest_amount = self.balance * (self.interest_rate / 100)
            updated_balance = self.balance + interest_amount
            return updated_balance, interest_amount                # Returns a tuple
        elif self.interest_rate == 0:
            raise ValueError("Error: Interest rate is zero")
        elif self.interest_rate < 0:
            raise ValueError("Error: Negative interest rate")
    
    def __str__(self):
        ''' Override same function from superclass. Print out bank details including new attribute.'''
        return f"Account {self.account_number} - Owner: {self.owner}, Balance: {self.balance: 0.2f}, Interest Rate: {self.interest_rate}%"
# end of SavingsAccount


class InsufficientFundsError(Exception):        # Create an object of base class Exception.
    pass
# end of InsufficientFundsError
    


# MAIN BODY

# Variables for testing
name = "Amy"
ch_account = 123456
sav_account = 666666
ch_balance = 0.99
sav_balance = 5000
dep_amt = 1000
wthdrw_amt = 10000
sav_interest_rate = 25


# Print checking account details.
print("\nCHECKING ACCOUNT:")
my_account = BankAccount(name, ch_account, ch_balance)                                  # Create an object of BankAccount superclass.
print(f"{my_account}")

# Checking: Make a deposit. 
deposit_made = my_account.deposit(dep_amt)
print(f"Deposit made: ${dep_amt}. New balance: ${my_account.balance: 0.2f}.")

# Checking: Make a withdrawal. 
withdraw_made = my_account.withdraw(wthdrw_amt)
print(f"Withdrawal made: ${wthdrw_amt}, New balance: ${my_account.balance: 0.2f}")

# Checking: Print summary.
print("\nCHECKING ACCOUNT SUMMARY: ", my_account)

# Print savings account details.
print("\nSAVINGS ACCOUNT:")
my_savings = SavingsAccount(sav_account, name, sav_balance, sav_interest_rate)          # Create an object of subclass SavingsAccount.
print(my_savings)

# Savings: Apply interest. 
new_sav_balance, sav_interest_amount = my_savings.apply_interest()

# Savings: Show interest earned.
print(f"Interest earned: ${sav_interest_amount: 0.2f}, New balance: ${new_sav_balance: 0.2f}")

# Savings: Make a deposit.
print(f"Deposit made: ${dep_amt: 0.2f}, New balance: ${my_savings.deposit(dep_amt)}")

# Savings: Make a withdrawal.
print(f"Withdrawal made: ${wthdrw_amt: 0.2f}, New balance: ${my_savings.withdraw(wthdrw_amt)}")

# Savings: Print summary.
print("\nSAVINGS ACCOUNT SUMMARY: ", my_savings)

