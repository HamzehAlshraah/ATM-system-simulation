import streamlit as st
data = {
    "12345": {"User Name": "Sarah Johnson", "Password": 8432, "Amount": 1000},
    "67890": {"User Name": "James Smith", "Password": 5291, "Amount": 1126},
    "24680": {"User Name": "Emma Williams", "Password": 1873, "Amount": 1500},
    "13579": {"User Name": "John Brown", "Password": 9064, "Amount": 4200},
    "98765": {"User Name": "Olivia Davis", "Password": 3208, "Amount": 560},
    "54321": {"User Name": "William Miller", "Password": 7842, "Amount": 2351},
    "11111": {"User Name": "Isabella Wilson", "Password": 4597, "Amount": 810},
    "33333": {"User Name": "Alexander Moore", "Password": 6752, "Amount": 1751},
    "44444": {"User Name": "Mia Taylor", "Password": 5931, "Amount": 930},
    "55555": {"User Name": "Lucas Anderson", "Password": 3027, "Amount": 2101}
}

MAX_TRANSACTION = 300  # The maximum limit for withdrawal or deposit.

class ATM:
    def __init__(self, user):
        self.user = user
        self.balance = data[user]["Amount"]

    def withdraw_amount(self, amount):
        if 0 < amount <= MAX_TRANSACTION: #Check if the amount is between 0 and 300
            if self.balance >= amount:      #Check if the amount entered is less than the balance in the account
                self.balance -= amount      #Deduct the amount you entered from the balance in the account
                data[self.user]["Amount"] = self.balance   #Updating the amount in the account after withdrawal.
                return f"Withdrawal successful! New balance: {self.balance}"
            else:
                return "Not enough balance."
        else:
            return f"Amount must be between 1 and {MAX_TRANSACTION}."

    def deposit_amount(self, amount):
        if 0 < amount <= MAX_TRANSACTION:   #Check if the amount is between 0 and 300
            self.balance += amount    
            data[self.user]["Amount"] = self.balance  #Updating the amount in the account after deposit.
            return f"Deposit successful! New balance: {self.balance}"
        else:
            return f"Amount must be between 1 and {MAX_TRANSACTION}."

    def check_amount(self):
        return f"Current balance: {self.balance}"  #Display the balance in the account 


st.title("ATM System")


if "logged_in" not in st.session_state: 
    st.session_state["logged_in"] = False
    st.session_state["user"] = None


st.sidebar.header("Login")
user_input = st.sidebar.text_input("User ID")
password_input = st.sidebar.text_input("Password", type="password")

if st.sidebar.button("Login", key="login_btn"):  #The login process.

    if user_input in data and str(data[user_input]["Password"]) == password_input:   #Check if the user and password is correct
        st.session_state["logged_in"] = True
        st.session_state["user"] = user_input
        st.success(f"Welcome {data[user_input]['User Name'].split()[0]}!")     #Display a welcome message with the account holder's name
    else:
        st.error("Incorrect User ID or Password")


if st.session_state["logged_in"]:
    atm = ATM(st.session_state["user"])

    tab1, tab2, tab3, tab4 = st.tabs(["Withdraw", "Deposit", "Check Balance", "Logout"])

    with tab1:
        withdraw_amount = st.number_input(
            "Enter amount to withdraw", min_value=0, max_value=MAX_TRANSACTION, step=10, key="withdraw_input"
            )  # Entering the withdrawal amount.

        if st.button("Withdraw", key="withdraw_btn"):
            st.info(atm.withdraw_amount(withdraw_amount))   #Displaying the amount in the account after the withdrawal.


    with tab2:
        deposit_amount = st.number_input(
            "Enter amount to deposit", min_value=0, max_value=MAX_TRANSACTION, step=10, key="deposit_input"
        )   #Entering the deposit amount.

        if st.button("Deposit", key="deposit_btn"):
            st.info(atm.deposit_amount(deposit_amount))   #Displaying the amount in the account after the deposit.


    with tab3:
        if st.button("Check Balance", key="check_btn"): 
            st.success(atm.check_amount())          #Display the balance in the account 

    with tab4:
        if st.button("Logout", key="logout_btn"):   #The logout process.
            st.session_state.clear()
            st.warning("You have logged out.")