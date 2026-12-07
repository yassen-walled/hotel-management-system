rooms={101:500,102:700,103:1000,104:1200,105:1500}
booked=[]
customers=[]
guests={}
room_discount={}
hotel_info=("yassen hotel ","suez")
valid_rooms=set(rooms)
def view_rooms():
    """show all rooms and if thay are booked"""
    for room,price in rooms.items():
        if room in booked:
            print(room,price,"Booked")
        else:
            print(room,price,"Available")
def book_room(room):
    """book a room and return a message"""
    if room not in rooms:
        return "Room does not exist"
    elif room in booked:
        return "Room is already booked"
    else:
        booked.append(room)
        return"Room booked successfully"
def check_in(name,phone,room):
    """check in a guest and return discount and message"""
    if len(phone)!=11:
        return 0,"phone number must be 11 digits"
    elif room not in rooms:
        return 0,"Room does not exist"
    elif room not in booked:
        return 0,"Room is not booked"
    elif name in customers:
        return 5,"Welcome back! You get a 5% discount"
    else:
        customers.append(name)
        guests[name]=phone
        return 0,"Welcome! You first time with us"
def check_out(room,discount):
    """check out a gest and return the total bill"""
    if room in booked:
        booked.remove(room)
        total=rooms[room]
        total=total-total*discount/100
        return total
    return None
def cancel_booking(room):
    """cancel a booking and return a meesage"""
    if room in booked:
        booked.remove(room)
        return "Booking cancelled"
    return "room is not booked"
def read_number(prompt):
    """read a number and ask again if the input is not a number"""
    while True:
        text=input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Please enter a number")
print("Welcome to",hotel_info[0])
while True:
    print("1.Book a Room")
    print("2.View Rooms")
    print("3.Check-in")
    print("4.Check-out")
    print("5.Guest information")
    print("6.Cancel Booking")
    print("7.Exit")
    choice=read_number("Enter your choice:")
    if choice==1:
        room=read_number("Enter your number:")
        print(book_room(room))
        
    elif choice==2:
        view_rooms()
    elif choice==3:
        name=input("Enter your name:")
        phone=input("Enter your phone number:")
        room=read_number("Enter room number:")
        discount,message=check_in(name,phone,room)
        room_discount[room]=discount
        print(message)
    elif choice==4:
        room=read_number("Enter room number:")   
        total=check_out(room,room_discount.get(room,0)) 
        if total is None:
            print("Room is not booked")
        else:
            room_discount.pop(room,None)
            print("Total bill:",total)
            print("Check_out done")
    elif choice==5:
        if len(guests)==0:
            print("No guests yet")
        else:
            for name,phone in guests.items():
                print("Name:",name,"Phone:",phone)
    elif choice==6:
        room=read_number("Enter room number to cancel:")
        print(cancel_booking(room)) 
    elif choice==7:
        print("Goodbye")   
        break
    else:
        print("invalide choice")     







