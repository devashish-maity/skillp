Tkinter Login Form

A simple desktop login form built with Python's Tkinter library, styled after the Flipkart login page. It shows a logo, email and password fields, and a login button that checks the entered credentials and shows a popup with the result.

Features
GUI window built with Tkinter
Logo image loaded and resized with Pillow
Email and password input fields (password is hidden with *)
Login button that validates credentials
Success and error popups using messagebox
Requirements
Python 3.x
Pillow (pip install pillow)
Tkinter (comes built in with Python on Windows)
Project Structure
req/
├── gui-tkr.py          # main script
├── logflipkart.jpg     # logo image (optional)
├── favicon.ico         # window icon (optional)
└── README.md
Setup
Clone or download this project and open the folder in VS Code.
Create and activate a virtual environment:
python -m venv venv
venv\Scripts\activate
Install Pillow:
python -m pip install pillow
How to Run
python gui-tkr.py

Or open gui-tkr.py in VS Code and click the Run button.

Test Credentials
Field	Value
Email	1235
Password	dfssgw
Common Errors
Error	Fix
ModuleNotFoundError: No module named 'PIL'	Run python -m pip install pillow with the venv activated.
TclError: bitmap "favicon.ico" not defined	Add a real .ico file named favicon.ico to the project folder, or comment out the root.iconbitmap(...) line.
FileNotFoundError: logflipkart.jpg	Add the logo image to the project folder, or comment out the image lines.
Concepts Used
Tk() – creates the main window
Label – displays text or images
Entry – single-line text input
Button – clickable button linked to a function with command=
pack() – places widgets in the window
mainloop() – keeps the window open and responsive
Note

This is a learning project. The credentials are hard-coded for practice only, and real applications should never store passwords in code.