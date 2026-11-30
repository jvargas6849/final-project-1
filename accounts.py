class Account(object):

    def __init__(self, name: str, password: str, balance: float = 0.00) -> None:
        """
        Initialize the account with a name, password and a starting balance
        """
        self.__name = name
        self.__password = password
        self.__balance = float(balance)

    def get_username(self) -> str:
        """
        Return the account username
        :return: name of the account
        """
        return self.__name

    def get_balance(self) -> float:
        """
        Return the account balance
        :return: the current account balance
        """
        return self.__balance

    def verify_password(self, password: str) -> bool:
        """
        Checks if the password given by the user is the correct one
        :param password: the password entered by the user
        :return: True if the password matches, otherwise False
        """
        return self.__password == password

    def deposit(self, amount: float) -> None:
        """
        Deposit the amount to the account
        :param amount: the amount to deposit
        """
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        self.__balance += amount

    def withdraw(self, amount:float) -> None:
        """
        Withdraw the amount from the account
        :param amount: the amount to withdraw
        """
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        elif amount > self.__balance:
            raise ValueError("Amount cannot be greater than the balance")

        self.__balance -= amount

    def __str__(self) -> str:
        """
        Return the string representation of the account
        :return: the string of the username and balance
        """
        return f"The account name of {self.get_username()} has now a balance of ${self.get_balance():.2f}."