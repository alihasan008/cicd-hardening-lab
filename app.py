import os

def insecure_function():
    password = "hardcoded_password"  # Secret exposed
    os.system("ls -la")  # Command injection risk

insecure_function()
