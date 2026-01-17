import tkinter as tk

users = {"EishaA@gmail.com" : "Eisha1"}

def sign_in(email, password):
  if not email or not password: 
    return "invalid input"
  if email not in users:
    return "Email does not exist"
  if password != users[email]:
    return "incorrect password"

  return "sign in successful"

def create_account(email , password):
  if not email or not password:
    return "invalid input"
  if "@" not in email or "." not in email.split("@")[1]:
    return" invalid email"
  if email in users:
    return "already exist"
  if len(password) < 8 :
    return "weak password"
  
  has_numbers = False
  for char in password:
    if char.isdigit():
      has_numbers = True
      break
  if not has_numbers:
   return "weak password"
  users[email] = password
  return "account created successfully"



def handle_login():
    email = email_entry.get()
    password = password_entry.get()
    result = sign_in(email, password)
    message_label.config(text=result)


root = tk.Tk()
root.title("Test")
root.geometry("900x450")
root.configure(bg="#ffc0c0")

heading = tk.Label(
    root,
    text="Welcome to the login system",
    font=("Arial", 24, "bold italic"),
    fg="#800020",
    bg="#ffc0c0"
)
heading.pack(pady=20)

middle_frame = tk.Frame(root,bg="#ffc0c0")
middle_frame.pack(pady=30)


login_button= tk.Button(
  middle_frame,
  text="Login",
  font=("Arial", 14, "bold italic"),
  fg="white",
  bg= "#800020",
  width=15,
  command=handle_login
)
login_button.pack(side="left", padx=10)

create_button=tk.Button(
  middle_frame,
  text="Create Account",
  font=("Arial", 14, "bold italic"),
  fg = "white",
  bg = "#800020",
  width=15,
  command=handle_login


)
create_button.pack(side="left", padx=10)

input_frame = tk.Frame(root, bg="#ffc0c0")
input_frame.pack(pady=20)

message_label = tk.Label(
    root,
    text="",
    font=("Arial", 11, "bold"),
    fg="#800020",
    bg="#ffc0c0"
)
message_label.pack(pady=10)


email_label = tk.Label(
  input_frame, 
  text="Email",
  font=("Arial",12,"bold"),
  bg = "#ffc0c0",
  fg="#800020"
)

email_label.grid(row=0,column = 0, pady=5 , sticky="e")
email_entry = tk.Entry(input_frame, width=30)
email_entry.grid(row=0,column=1, pady=5)


password_label = tk.Label(
  input_frame, 
  text="Password",
  font=("Arial",12,"bold"),
  bg = "#ffc0c0",
  fg="#800020"
)

password_label.grid(row=1,column = 0, pady=5 , sticky="e")
password_entry = tk.Entry(input_frame, width=30, show = "*")
password_entry.grid(row=1,column=1, pady=5)


root.mainloop()
