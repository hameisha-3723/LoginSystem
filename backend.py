users = {"maria@gmail.com" : "MariaKhan1"}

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

