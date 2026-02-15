from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

while True:
  try:
    print("[0] Stop")
    print("[1] Chrome")
    print("[2] Edge")
    web = int(input("Your selection : "))

    if web == 0:
      try:
        c = int(input("You Sure? \n[1] Yes\n[2] No"))
        if c == 1:
          break
        elif c == 2:
          continue
      except Exception as e:
        print(f"Error : {e}")

    if web == 1:
      try:
        c = int(input("You Sure? \n[1] Yes\n[2] No"))
        if c == 1:
          driver = webdriver.Chrome()
          break
        elif c == 2:
          continue
      except Exception as e:
        print(f"Error : {e}")

    if web == 2:
      try:
        c = int(input("You Sure? \n[1] Yes\n[2] No"))
        if c == 1:
          driver = webdriver.Edge()
          break
        elif c == 2:
          continue
      except Exception as e:
        print(f"Error : {e}")


    else:
      print("Invalid, try again")
  
  except Exception as e:
    print(f"Invalid, try again \n Error : {e}")


driver.get("https://gemini.google.com")


time.sleep(5)

driver.quit()