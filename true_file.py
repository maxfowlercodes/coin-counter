data = ""
accepted_values = [100, 200, 500, 1000, 2000, 5000, 1, 2]

coin_values = {
    "2": ["£2", 20, "120", 12.00],
    "1": ["£1", 20, "175", 8.75],
    "5000": ["50P", 10, "160", 8],
    "2000": ["20P", 10, "250", 5],
    "1000": ["10P", 5, "325", 6.5],
    "500": ["5P", 5, "325", 3.25],
    "200": ["2P", 1, "356", 7.12],
    "100": ["1P", 1, "456", 3.56]
}

users = {
    "name": '', 
    "accuracy_rate": 0,
    "correct_totals": 0,
    "wrong_totals": 0,
    "total_value": 0,
    "most_recent": ''
}

def file_open():
    file = open('system-file.txt', 'r')
    length_of_file = len(file.read())
    print(length_of_file)

    if length_of_file > 0:
        line = file.readline()
        line = line.split(',') 
        print(line)
        users["correct_totals"] = int(users["correct_totals"])
        users["wrong_totals"]  = int(users["wrong_totals"])

    else:
        print("New user system starting.")
        users["name"] = ""
        users["accuracy_rate"] = 0
        users["correct_totals"] = 0
        users["wrong_totals"] = 0
        users["total_value"] = 0
        users["most_recent"] = ""
        users["wrong_totals"], users["correct_totals"], users["accuracy_rate"] = 0,0, 100

    file.close()


def coin_validation():
    coin_type = input("What money value was collected today? (5p, 10p, 20p, 50p, £1, £2): ")
    try:        
        coin_type = coin_type.replace('p', '')
        coin_type = int(coin_type)
        coin_type = coin_type * 100
        if coin_type not in accepted_values:
            print("COIN TYPE NOT FOUND")
            coin_validation()

    except:
        coin_type = coin_type.replace('£', '')
        coin_type = int(coin_type)

    if coin_type not in accepted_values:
                print("COIN TYPE NOT FOUND")
                coin_validation()

    return coin_type


def start_system():

    print("-" * 20)
    print("Coin Counting System")
    print("-" * 20)



    name = input("Enter name of user: ")
    users["name"] = name
    coin_type = coin_validation()
    coin_weight = coin_values[str(coin_type)][2]
    bag_weight = input(f"How much does the bag weigh? Expected weight is {coin_weight} grams: ")


    if bag_weight > coin_weight:
        print(f"Bag is {bag_weight - coin_weight} grams heavier than expected. ")
        coins_to_remove = round((bag_weight - coin_weight) / (coin_values[coin_type][3]))
        print(f"Please remove {coins_to_remove} coins from the bag.")
    elif bag_weight < coin_weight:
        print(f"Bag is {coin_weight - bag_weight} grams lighter than expected. ")
        coins_to_remove = abs(round((bag_weight - coin_weight) / (coin_values[coin_type][3])))
        bag_weight = int(bag_weight)
        coin_weight = int(coin_weight)
        coin_type = str(coin_type)
    else:
        print("Bag is correct weight.")
        coins_to_remove = 0

    if coins_to_remove == 0:
        users["correct_totals"] += 1
    if users["accuracy_rate"] > 100:
        users["accuracy_rate"] += 10
    else:
        users["wrong_totals"] += 1
    if users["accuracy_rate"] < 0:
        users["accuracy_rate"] -= 10

    return bag_weight, coin_weight, coin_type, name


def save_to_file(users, coin_values, coin_type, data):
    data = data, users["name"]
    data = data, users["accuracy_rate"]
    data = data, users["correct_totals"]
    data = data,  users["wrong_totals"]
    data = data,  users["total_value"]
    data = data,  users["most_recent"]

    file = open('system-file.txt', 'w')
    data = str(data)
    data = data.replace("(", "")
    data = data.replace(")", "")
    data = data.replace("'", "")
    file.write(data)
    file.write("")
    file.close()


file_open()
bag_weight, coin_weight, coin_type, name = start_system()
users["total_value"] += int(coin_values[str(coin_type)][1])
save_to_file(users, coin_values, coin_type, data)