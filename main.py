rooms={101:300,105:300,110:400,115:500,120:600}
booked=[]
customers={}
hotel_info=("CRAZY hotel ","elsokhna")
discount=0


def read_room(prompt):
    """read a room number and keep asking until the input is a number"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number")


def view_rooms():
    print("available rooms and their prices:")
    for room,price in rooms.items():
        if room in booked:
            print(room,price,"Booked")
        else:
            print(room,price,"Available")


def book_room(room):
    if room not in rooms:
        return "Room does not exist"
    elif room in booked:
        return "Room is already booked"
    else:
        booked.append(room)
        return "Room booked successfully"


def check_in(name,phone):
    if len(phone)!=11:
        return 0, "phone number must be 11 digits"
    elif name in customers:
        return 18, "Welcome back! You get a 18% discount"
    else:
        customers[name]=phone
        return 0, "Welcome! You first time with us"


def check_out(room,discount):
    if room in booked:
        booked.remove(room)
        total=rooms[room]
        total=total-total*discount/100
        return total
    return None


def cancel_booking(room):
    if room in booked:
        booked.remove(room)
        return "Booking cancelled"
    return "room is not booked"


print("Welcome to",hotel_info[0])
while True:
    print("1.View Rooms")
    print("2.book a Room")
    print("3.Check-in")
    print("4.Check-out")
    print("5.Cancel Booking")
    print("6.Exit")
    choice=input("Enter your choice (1-6):")
    if choice=="1":
        view_rooms()

    elif choice=="2":
        room=read_room("enter room number:")
        print(book_room(room))

    elif choice=="3":
        name=input("enter your name:")
        phone=input("enter your phone number:")
        discount,message=check_in(name,phone)
        print(message)

    elif choice=="4":
        room=read_room("enter room number:")
        total=check_out(room,discount)
        if total is not None:
            print("your total bill is:",total)
            discount=0
        else:
            print("room is not booked")

    elif choice=="5":
        room=read_room("enter room number:")
        print(cancel_booking(room))

    elif choice=="6":
        print("Thank you for using our hotel management system. Goodbye!")
        break

    else:
        print("invalid choice")
