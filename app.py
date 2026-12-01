members = {"M001": "standard", "M002": "off-peak",
           "M003": "student",  "M004": "none"}
 
prices = {"standard": 4.50, "off-peak": 3.20,
          "student": 2.80,   "none": 7.00}


def ask_for_id():
    id = input("Please enter your ID: ")
    print(f"Logged the ID: {id}")
    return id
 
def look_up_member(member_id):
    if member_id in members:
        return members[member_id]
    else:
        return "none"
 
def work_out_price(member_type):
    return prices[member_type]
 
def show_ticket(member_type, price):
    print("Here is your ticket: ")
    print(member_type, price)
 
def main():
    member_id = ask_for_id()
    member_type = look_up_member(member_id)
    price = work_out_price(member_type)
    show_ticket(member_type, price)
 
main()
