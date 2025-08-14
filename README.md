USSD Recharge and Data Service Simulation

This Python program simulates a USSD menu system similar to what mobile networks provide for buying airtime, buying data, borrowing credit, and checking balance.

The program allows a user to:

Enter a USSD code (*555#)

Buy airtime (₦100, ₦200, or ₦500)

Buy data (₦200, ₦500, or ₦1000)

Borrow airtime or data

Check their balance

Exit the program

 Features

Buy Airtime – User can choose from preset amounts (₦100, ₦200, ₦500).

Buy Data – User can choose from preset amounts (₦200, ₦500, ₦1000).

Borrow – User can borrow either airtime or data (same preset options).

Check Balance – View the current account balance.

Exit – End the session.

 How It Works

User is prompted to enter a USSD code (*555#).

If the code is correct, the main menu is displayed.

User selects an option by entering the corresponding number.

Depending on the choice, they can:

Deduct from balance (buying)

Add to balance (borrowing)

View balance

Exit program

The program uses only one while loop to keep the session running until the user exits.
