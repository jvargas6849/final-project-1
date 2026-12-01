import csv
import os

from PyQt6.QtWidgets import *
from accounts import Account
from gui import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.search_button.clicked.connect(self.search)
        self.clear_button.clicked.connect(self.clear)
        self.enter_button.clicked.connect(self.enter)
        self.account = Account("", "", 0)

    def search(self) -> None:
        """
        Takes in the users input for username and password
        Searches if its in account.csv
        Allows them to access withdraw and deposit if password matches
        A new account it creates new username and password based on input with starting balance of 0
        if an error occurs, everything is cleared out with the error being displayed
        """
        username = self.username_input.text()
        password = self.password_input.text()
        username_exist = False

        if username == "" or password == "":
            self.clear()
            self.sum_label.setText("Please enter both username and password")
            return

        with open('accounts.csv', 'a+', newline='') as output:
            writer = csv.writer(output)
            output.seek(0)

            if os.path.getsize('accounts.csv') == 0:
                writer.writerow(['Username', 'Password', 'Balance'])

            """
            used AI for lines 45-48
            Main purpose was to skip the header of the csv file
            """
            output.seek(0)
            reader = csv.reader(output)
            next(reader, None)

            if not username.isalpha():
                self.clear()
                self.sum_label.setText('The username must only contain letters to be valid')
                return

            for row in reader:
                if row[0] == username:
                    username_exist = True
                    account = Account(row[0], row[1], row[2])
                    if account.verify_password(password):
                        self.account = account
                        self.welcome_label.setText('Welcome ' + self.account.get_username())
                        break
                    else:
                        self.clear()
                        self.sum_label.setText('Incorrect Password')
                        return

            if not username_exist:
                self.account = Account(username, password, 0)
                self.welcome_label.setText('Welcome New User! Current balance is 0')
                writer.writerow([self.account.get_username(), password, self.account.get_balance()])

        self.info_label.show()
        self.withdraw_radioButton.show()
        self.deposit_radioButton.show()
        self.amount_label.show()
        self.amount_input.show()
        self.enter_button.show()
        self.clear_button.show()
        self.welcome_label.show()
        self.sum_label.setText("")

    def clear(self) -> None:
        """
        clear the username and password of the account
        hides the deposit and withdraw buttons, enter and clear button.
        """
        """
        Used AI for lines 91-98
        Main purpose was to have both button be unchecked 
        once cleared
        """
        self.withdraw_radioButton.setAutoExclusive(False)
        self.deposit_radioButton.setAutoExclusive(False)

        self.withdraw_radioButton.setChecked(False)
        self.deposit_radioButton.setChecked(False)

        self.withdraw_radioButton.setAutoExclusive(True)
        self.deposit_radioButton.setAutoExclusive(True)

        self.info_label.hide()
        self.withdraw_radioButton.hide()
        self.deposit_radioButton.hide()
        self.amount_label.hide()
        self.amount_input.hide()
        self.enter_button.hide()
        self.clear_button.hide()
        self.welcome_label.hide()

        self.welcome_label.setText('')
        self.sum_label.setText("")
        self.amount_input.setText('')
        self.username_input.setText('')
        self.password_input.setText('')

        self.account = Account("", "", 0)

    def enter(self) -> None:
        """
        allows the user to either withdraw or deposit money from the account
        if the user has any error occurs, an error will be displayed
        """
        try:
            amount = float(self.amount_input.text())
        except ValueError:
            self.sum_label.setText("Please enter a valid number for the amount.")
            self.amount_input.setText('')
            return

        try:
            if self.withdraw_radioButton.isChecked():
                self.account.withdraw(amount)
            elif self.deposit_radioButton.isChecked():
                self.account.deposit(amount)
            else:
                self.sum_label.setText("Please enter either withdraw or deposit")
                return

            self.update_csv()
            self.sum_label.setText(str(self.account))
            self.amount_input.setText('')

        except ValueError as ve:
            self.sum_label.setText(str(ve))
            self.amount_input.setText('')
            return

    def update_csv(self) -> None:
        """
        updates the balance of the account on the csv file
        """

        rows = []

        with open('accounts.csv', 'r', newline='') as file:
            reader = csv.reader(file)

            for row in reader:
                if row[0] == self.account.get_username():
                    row[2] = self.account.get_balance()

                rows.append(row)

        with open('accounts.csv', 'w', newline='') as output_file:
            writer = csv.writer(output_file)
            writer.writerows(rows)

