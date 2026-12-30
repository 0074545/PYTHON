#LAB 3
passenger_name = "Rahul Sharma"
passenger_age = 28
gender = "Male"
mobile_number = 9876543210

print("Passenger Name :", passenger_name)
print("Passenger Age :", passenger_age)
print("Gender :", gender)
print("Mobile Number :", mobile_number)

train_name = "Rajdhani Express"
seat_number = "B2-45"
ticket_price = 2450
journey_date = "25-May-2026"

print("Train Name :", train_name)
print("Seat Number :", seat_number)
print("Ticket Price :", ticket_price)
print("Journey Date :", journey_date)

number_of_passengers = 3
ticket_price = 2450

total_fare = number_of_passengers * ticket_price
print("Total Fare :", total_fare)

gst_percentage = 5

gst_amount = (total_fare * gst_percentage) / 100
print("GST Amount :", gst_amount)

final_amount = total_fare + gst_amount
print("Final Payable Amount :", final_amount)

print("----------- Indian Railways Ticket -----------")
print("Passenger Name :", passenger_name)
print("Train Name 	:", train_name)
print("Seat Number	:", seat_number)
print("Journey Date   :", journey_date)
print("Passengers 	:", number_of_passengers)
print("Ticket Fare	:", total_fare)
print("GST Amount 	:", gst_amount)
print("Final Amount   :", final_amount)
print("----------------------------------------------")


#LAB 4

passenger_name = "Rahul Sharma"
ticket_status = "Confirmed"

if ticket_status == "Confirmed":
 	print("Ticket is Confirmed")
  
waiting_list = 3

if waiting_list == 0:
 	print("Ticket Confirmed")
else:
 	print("Ticket is in Waiting List")

ticket_status = "RAC"

if ticket_status == "Confirmed":
 	print("Seat Allocated Successfully")
elif ticket_status == "RAC":
 	print("Partial Reservation Available")
else:
 	print("Ticket is in Waiting List")
  
age = 65
if age >= 60:
 	print("Passenger Eligible for Senior Citizen Discount")

age = 65
is_ticket_confirmed = True

if age >= 60 and is_ticket_confirmed == True:
 	print("Passenger eligible for Senior Citizen Benefits")
  
ticket_status = "Confirmed"
payment_status = "Paid"

if ticket_status == "Confirmed" and payment_status == "Paid":
 	print("Ticket Successfully Booked")
elif ticket_status == "RAC":
 	print("Partial Seat Reservation Available")
else:
 	print("Booking Pending")
  

#LAB 5
passenger_age = 25
ticket_confirmed = True

if passenger_age >= 18 and ticket_confirmed:
   print("Passenger Eligible for Travel")
   
confirmed_seat = False
rac_seat = True

if confirmed_seat or rac_seat:
   print("Reservation Available")
   
ticket_cancelled = False

if not ticket_cancelled:
   print("Ticket is Active")
   
passenger_age = 65
payment_completed = True

if passenger_age >= 60 and payment_completed:
   print("Senior Citizen Reservation Approved")
   
available_seats = 5
payment_status = True

if available_seats > 0 and payment_status:
   print("Ticket Confirmed Successfully")
else:
   print("Reservation Failed")
   
valid_id_proof = True
booking_time_valid = True

if valid_id_proof and booking_time_valid:
   print("Tatkal Booking Allowed")
else:
   print("Tatkal Booking Denied")

passenger_name = "Rahul Sharma"
passenger_age = 30
available_seats = 2
payment_completed = True
ticket_cancelled = False

if (
   passenger_age >= 18 and
   available_seats > 0 and
   payment_completed and
   not ticket_cancelled
):
   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Reservation Status : Confirmed")
else:
   print("Reservation Failed")


#lab 6

total_seats = 5

while total_seats > 0:
    print("Seat Booked Successfully")
    print("Remaining Seats:", total_seats - 1)
    total_seats -= 1

print("All Seats Are Filled")

print("Available Seat Numbers:")

for seat in range(1, 11):
    print("Seat Number:", seat)
    
total_seats = 5

for booking in range(1, 10):

    if booking > total_seats:
        print("No Seats Available")
        break

    if booking == 3:
        print("Checking Special Reservation")
        continue

    pass

    print("Seat", booking, "Booked Successfully")
    
# LAB 7

passenger_name = "  rahul sharma  "
train_name = "rajdhani express"

print("Original Passenger Name:", passenger_name)

print("Uppercase Name:", passenger_name.upper())

print("Formatted Name:", passenger_name.strip().title())

print("Train Name:", train_name.upper())

updated_train = train_name.replace("rajdhani", "Vande Bharat")

print("Updated Train Name:", updated_train)



passenger_name = "Priya Patel"
train_number = 12951
seat_number = "B2-45"
fare = 1250

print(f"Passenger Name : {passenger_name}")
print(f"Train Number   : {train_number}")
print(f"Seat Number    : {seat_number}")
print(f"Ticket Fare    : ₹{fare}")

ticket_id = "WRB24567"

zone = ticket_id[0:2]

coach = ticket_id[2:4]

ticket_number = ticket_id[4:]

print("Ticket ID:", ticket_id)

print("Railway Zone:", zone)

print("Coach Number:", coach)

print("Ticket Number:", ticket_number)

#LAB 8

passengers = ["Rahul Sharma", "Priya Patel", "Amit Verma"]

print("Passenger Reservation List:")
print(passengers)

print("\nFirst Passenger:", passengers[0])

print("Second Passenger:", passengers[1])

print("Third Passenger:", passengers[2])

passengers = ["Rahul Sharma", "Priya Patel", "Amit Verma"]

print(passengers)

passengers.append("Sneha Joshi")
print(passengers)

passengers.remove("Amit Verma")
print(passengers)

passengers.insert(1, "Rohan Mehta")
print(passengers)

removed_passenger = passengers.pop(2)
print(passengers)

print("\nUpdated Reservation List:")
print(passengers)



#LAB 9

train = {
    "Train_Number": 12951,
    "Train_Name": "Mumbai Rajdhani Express",
    "Source": "Mumbai",
    "Destination": "Delhi",
    "Available_Seats": 120
}

print("Train Information:")
print(train)

print("\nTrain Number:", train["Train_Number"])
print("Train Name:", train["Train_Name"])
print("Source Station:", train["Source"])
print("Destination Station:", train["Destination"])
print("Available Seats:", train["Available_Seats"])

train = {
    "Train_Number": 12951,
    "Train_Name": "Mumbai Rajdhani Express",
    "Available_Seats": 120
}

print(train)

print("Train Name:", train["Train_Name"])
print("Available Seats:", train["Available_Seats"])

train["Available_Seats"] = 95
print(train)

train.update({"Platform": 4})
print(train)

train.pop("Platform")
print(train)

print("\nUpdated Train Record:")
print(train)



# LAB 10


seats = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_seats = [seat for seat in seats if seat % 2 == 0]

print("Available Seats:")
print(seats)

print("\nEven Numbered Seats:")
print(even_seats)

trains = {
    "Rajdhani": 120,
    "Duronto": 95,
    "Garib Rath": 40,
    "Shatabdi": 60
}

# Dictionary comprehension
available_trains = {
    train: seats
    for train, seats in trains.items()
    if seats > 50
}

# Display result
print("Trains With More Than 50 Seats:")
print(available_trains)



# LAB 11 


def welcome_message():
   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Welcome to Railway Reservation System")
   

welcome_message()


def book_ticket(passenger_name, train_name):
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Reservation Status : Confirmed")


book_ticket(
   "Rahul Sharma",
   "Rajdhani Express")


def calculate_fare(ticket_price, passengers):
   total_amount = ticket_price * passengers
   return total_amount


final_fare = calculate_fare(2450, 2)
print("Final Fare :", final_fare)


def verify_passenger(age):
   if age >= 18:
       return "Eligible for Reservation"
   else:
       return "Not Eligible"
    

result = verify_passenger(25)
print(result)


def generate_ticket(
   passenger_name,
   train_name,
   seat_number):
   print("===================================")
   print(" Railway Reservation Ticket ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)
   

generate_ticket(
   "Priya Singh",
   "Shatabdi Express",
   "B2-21")

def final_booking_system():

   passenger_name = "Rahul Sharma"
   train_name = "Rajdhani Express"
   seat_number = "A1-12"
   ticket_price = 2450

   print("===================================")
   print(" Indian Railways Reservation ")
   print("===================================")
   print("Passenger Name :", passenger_name)
   print("Train Name :", train_name)
   print("Seat Number :", seat_number)
   print("Ticket Price :", ticket_price)
   print("Reservation Confirmed")
   
final_booking_system()



#LAB 12

def reservation_status(
   passenger_name,
   ticket_status="Confirmed"):
   print("Passenger Name :", passenger_name)
   print("Ticket Status :", ticket_status)
   

reservation_status("Rahul Sharma")
reservation_status("Amit Verma", "Waiting")


def passenger_booking(*passengers):
   print("Passenger List:")
   for name in passengers:
       print("Passenger :", name)
       

passenger_booking(
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma",
   "Neha Kapoor")


def ticket_details(**details):
   print("Ticket Information:")
   for key, value in details.items():
       print(key, ":", value)
       
       
ticket_details(
   passenger_name="Rahul Sharma",
   train_name="Rajdhani Express",
   seat_number="B1-21",
   fare=2500,
   status="Confirmed")


def seat_countdown(seats):
   if seats == 0:
       print("All Seats Booked")
       return
   print("Remaining Seats :", seats)
   seat_countdown(seats - 1)
   
   
seat_countdown(5)


def verify_passenger(passenger_number):
   if passenger_number == 0:
       print("Verification Completed")
       return
   print("Verifying Passenger :", passenger_number)
   verify_passenger(passenger_number - 1)
   

verify_passenger(3)


def final_booking(
   train_name="Rajdhani Express",
   *seat_numbers
):
   print("===================================")
   print(" Railway Reservation ")
   print("===================================")
   print("Train Name :", train_name)
   for seat in seat_numbers:
       print("Allocated Seat :", seat)
       
       
final_booking(
   "Rajdhani Express",
   "B1-21",
   "B1-22",
   "B1-23")




#LAB 13

ticket_fares = [2500, 800, 3200, 600]

discount_fare = lambda fare: fare - 200

print("Discounted Fare :", discount_fare(2500))

updated_fares = list(

   map(
       lambda fare: fare + 100,
       ticket_fares))

print(updated_fares)

reservation_status = [
   "Confirmed",
   "Waiting",
   "Confirmed",
   "RAC"]

confirmed_tickets = list(
   filter(
       lambda status: status == "Confirmed",
       reservation_status))

print(confirmed_tickets)

passengers = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]

seats = [
   "B1-21",
   "B1-22",
   "B1-23"]


reservation_data = list(
   zip(passengers, seats))


print(reservation_data)


passenger_list = [
   "Rahul Sharma",
   "Priya Singh",
   "Amit Verma"]


for index, passenger in enumerate(passenger_list):
   print(index, passenger)
   
ticket_fares = [2500, 800, 3200, 600]

valid_fares = list(
   filter(
       lambda fare: fare > 1000,
       ticket_fares))

final_fares = list(
   map(
       lambda fare: fare + 100,
       valid_fares))

passengers = ["Rahul", "Priya", "Amit"]
seats = ["S1", "S2", "S3"]
fares = [2500, 1800, 3200]


reservation_data = list(
   zip(passengers, seats, fares))


print("===================================")
print(" Railway Reservation Report ")
print("===================================")

for index, data in enumerate(reservation_data):

   passenger, seat, fare = data

   final_fare = (lambda x: x - 100)(fare)

   print("Reservation ID :", index + 1)
   print("Passenger :", passenger)
   print("Seat :", seat)
   print("Final Fare :", final_fare)
   print("-----------------------------------")
   




#  LAB 14

class Train:

   train_name = "Rajdhani Express"
   source_station = "Mumbai"
   destination_station = "Delhi"
   

train1 = Train()


print("Train Name :", train1.train_name)
print("Source Station :", train1.source_station)
print("Destination Station :", train1.destination_station)


class Passenger:

    passenger_name = "Rahul Sharma"
    seat_number = "B1-21"

    def display_ticket(self):

        print("Passenger Name :", self.passenger_name)
        print("Seat Number :", self.seat_number)
        print("Reservation Confirmed")
        

passenger1 = Passenger()


passenger1.display_ticket()


class Reservation:

   train_name = "Shatabdi Express"

   def reservation_status(self):
      print("Reservation Confirmed")
   

ticket1 = Reservation()
ticket2 = Reservation()


print(ticket1.train_name)
ticket1.reservation_status()

print(ticket2.train_name)
ticket2.reservation_status()


class RailwayReservation:

   train_name = "Rajdhani Express"
   passenger_name = "Priya Singh"
   seat_number = "A1-21"
   ticket_price = 2450

   def display_ticket(self):

       print("===================================")
       print(" Railway Reservation Ticket ")
       print("===================================")
       print("Passenger Name :", self.passenger_name)
       print("Train Name :", self.train_name)
       print("Seat Number :", self.seat_number)
       print("Ticket Price :", self.ticket_price)
       print("Reservation Status : Confirmed")
       

ticket = RailwayReservation()


ticket.display_ticket()





# LAB 15 ------------------------------------------------------------------------------------>


class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number
    ):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number
        

ticket1 = RailwayReservation(
    "Rahul Sharma",
    "Rajdhani Express",
    "A1-21")


print(ticket1.passenger_name)
print(ticket1.train_name)
print(ticket1.seat_number)


class Reservation:

    def __init__(
        self,
        passenger_name,
        seat_number
    ):
      self.passenger_name = passenger_name
      self.seat_number = seat_number
 
    def display_ticket(self):
 
        print("Passenger :", self.passenger_name)
        print("Seat Number :", self.seat_number)
        print("-----------------------------------")


ticket1 = Reservation(
    "Rahul Sharma",
    "B1-21")

ticket2 = Reservation(
    "Priya Singh",
    "B1-22")

ticket3 = Reservation(
    "Amit Verma",
    "B1-23")   


ticket1.display_ticket()
ticket2.display_ticket()
ticket3.display_ticket()


class RailwayReservation:

    def __init__(
        self,
        passenger_name,
        train_name,
        seat_number,
        ticket_price):

        self.passenger_name = passenger_name
        self.train_name = train_name
        self.seat_number = seat_number
        self.ticket_price = ticket_price
        print("Reservation Created Successfully")

    def display_ticket(self):

        print("===================================")
        print(" Railway Reservation Ticket ")
        print("===================================")
        print("Passenger Name :", self.passenger_name)
        print("Train Name :", self.train_name)
        print("Seat Number :", self.seat_number)
        print("Ticket Price :", self.ticket_price)

    def __del__(self):
        print("Reservation Cancelled")
        
        
ticket1 = RailwayReservation(
    "Neha Kapoor",
    "Rajdhani Express",
    "A1-25",
    2450)


ticket1.display_ticket()

del ticket1


# LAB 16 --------------------------------------------------------------------------------------------->


import re

def validate_pnr(pnr):
    pattern = r'^\d{8}$'
    if re.fullmatch(pattern, pnr):
        print("Valid PNR :", pnr)
    else:
        print("Invalid PNR :", pnr)
        
validate_pnr("43821756")   # Valid
validate_pnr("6793452")    # Invalid - only 7 digits
validate_pnr("8120AB63")   # Invalid - contains letters
validate_pnr("81204763")   # Valid


import re

def validate_seat(seat):
    pattern = r'^[A-Z][0-9]{1,2}$'
    if re.fullmatch(pattern, seat):
        print("Valid Seat Number :", seat)
    else:
        print("Invalid Seat Number :", seat)
        
validate_seat("B4")    # Valid
validate_seat("A12")   # Valid
validate_seat("D23")   # Valid
validate_seat("b4")    # Invalid - lowercase letter
validate_seat("23B")   # Invalid - wrong order
validate_seat("A")     # Invalid - missing digit


import re

def extract_train_numbers(text):
    pattern = r'\b[0-9]{4,5}\b'
    results = re.findall(pattern, text)
    print("Train Numbers Found :", results)
    return results
 
 
text = """
Booking confirmed for train 12951 Mumbai Rajdhani Express.
Passenger on train 12301 from Howrah to Delhi.
Train 12657 Bangalore Mail is on waitlist.
Coach number 4 berth 21 is assigned.
Train 19019 Dehradun Express departs at 06:20.
"""

extract_train_numbers(text)


import re

class TicketValidator:

    def __init__(self, pnr, train_no, seat, fare):
        self.pnr      = pnr
        self.train_no = train_no
        self.seat     = seat
        self.fare     = fare

    def validate(self):
        print("=" * 40)
        print("   IndRail Ticket Validation Report")
        print("=" * 40)

        # Validate PNR - exactly 8 digits
        if re.fullmatch(r'[0-9]{8}', self.pnr):
            print("PNR      :", self.pnr, "-> VALID")
        else:
            print("PNR      :", self.pnr, "-> INVALID")

        # Validate Train Number - 4 or 5 digits
        if re.fullmatch(r'[0-9]{4,5}', self.train_no):
            print("Train No :", self.train_no, "-> VALID")
        else:
            print("Train No :", self.train_no, "-> INVALID")

     
ticket1 = TicketValidator("43821756", "12951", "B4",  "880")
ticket2 = TicketValidator("6793452",  "1230X", "b12", "XX")

ticket1.validate()
ticket2.validate()


try:
    fare_amount = int(ticket1.fare)
    print("Ticket 1 Fare Conversion : SUCCESS")
except ValueError:
    print("Ticket 1 Fare Conversion : FAILED")

try:
    fare_amount = int(ticket2.fare)
    print("Ticket 2 Fare Conversion : SUCCESS")
except ValueError:
    print("Ticket 2 Fare Conversion : FAILED")
    

#LAB 17 ------------------------------------------------------------------------------------------------------------->>>>



import requests
import csv
from bs4 import BeautifulSoup


# --------------------------------------------------
# PART 1: FETCH WEBSITE
# --------------------------------------------------

url = "https://contentitvedant.github.io/Railway_Booking/index.html"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    print("Status Code:", response.status_code)
    print("Page Fetched Successfully")

except requests.exceptions.RequestException as e:
    print("Website Error:", e)


# --------------------------------------------------
# PART 2: DISPLAY TRAIN NUMBERS
# --------------------------------------------------

url = "https://contentitvedant.github.io/Railway_Booking/trains.html"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    train_numbers = soup.find_all(class_="train-number")

    print("\nTrain Numbers on IndRail:")
    print("=" * 30)

    for item in train_numbers:
        print(item.get_text(strip=True))

except requests.exceptions.RequestException as e:
    print("Error:", e)


# --------------------------------------------------
# PART 3: RAILWAY SCRAPER CLASS
# --------------------------------------------------

class RailwayScraper:

    def __init__(self):
        self.base_url = (
            "https://contentitvedant.github.io/Railway_Booking/"
        )

        self.session = requests.Session()

    # Fetch website page

    def get_soup(self, page):

        url = self.base_url + page

        response = self.session.get(url, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        print("Fetched:", url, "| Status:", response.status_code)

        return soup

    # --------------------------------------------------
    # PART 4: GET TRAIN SCHEDULE
    # --------------------------------------------------

    def get_train_schedule(self):

        soup = self.get_soup("trains.html")

        table = soup.find(id="train-schedule-table")

        if table is None:
            raise ValueError("Train schedule table not found.")

        tbody = table.find("tbody")

        if tbody is None:
            raise ValueError("Train schedule tbody not found.")

        rows = tbody.find_all("tr")

        trains = []

        for row in rows:

            cells = row.find_all("td")

            if len(cells) < 7:
                continue

            trains.append({

                "train_no": cells[0].get_text(strip=True),

                "train_name": cells[1].get_text(strip=True),

                "from": cells[2].get_text(strip=True),

                "to": cells[3].get_text(strip=True),

                "departure": cells[4].get_text(strip=True),

                "arrival": cells[5].get_text(strip=True),

                "duration": cells[6].get_text(strip=True)

            })

        return trains

    # --------------------------------------------------
    # PART 5: GET PASSENGER RECORDS
    # --------------------------------------------------

    def get_passengers(self):

        soup = self.get_soup("passengers.html")

        table = soup.find(id="passenger-records-table")

        if table is None:
            raise ValueError("Passenger records table not found.")

        tbody = table.find("tbody")

        if tbody is None:
            raise ValueError("Passenger records tbody not found.")

        rows = tbody.find_all("tr")

        passengers = []

        for row in rows:

            name = row.find(class_="passenger-name")
            date = row.find(class_="journey-date")
            travel_class = row.find(class_="travel-class")
            seat = row.find(class_="seat-number")
            fare = row.find(class_="fare")

            if not all([name, date, travel_class, seat, fare]):
                continue

            passengers.append({

                "pnr": row.get("data-pnr", ""),

                "name": name.get_text(strip=True),

                "date": date.get_text(strip=True),

                "class": travel_class.get_text(strip=True),

                "seat": seat.get_text(strip=True),

                "fare": fare.get_text(strip=True)

            })

        return passengers

    # --------------------------------------------------
    # PART 6: GET SEAT AVAILABILITY
    # --------------------------------------------------

    def get_seat_availability(self):

        soup = self.get_soup("seat-availability.html")

        table = soup.find(id="seat-availability-table")

        if table is None:
            raise ValueError("Seat availability table not found.")

        tbody = table.find("tbody")

        if tbody is None:
            raise ValueError("Seat availability tbody not found.")

        rows = tbody.find_all("tr")

        available = []

        for row in rows:

            train_name = row.find(class_="train-name")
            seats_sl = row.find(class_="seats-sl")
            seats_3a = row.find(class_="seats-3a")
            seats_2a = row.find(class_="seats-2a")
            seats_1a = row.find(class_="seats-1a")

            if not all([
                train_name,
                seats_sl,
                seats_3a,
                seats_2a,
                seats_1a
            ]):
                continue

            available.append({

                "train_no": row.get("data-train", ""),

                "train_name": train_name.get_text(strip=True),

                "seats_sl": seats_sl.get_text(strip=True),

                "seats_3a": seats_3a.get_text(strip=True),

                "seats_2a": seats_2a.get_text(strip=True),

                "seats_1a": seats_1a.get_text(strip=True)

            })

        return available


# --------------------------------------------------
# PART 7: CREATE SCRAPER OBJECT
# --------------------------------------------------

scraper = RailwayScraper()


# --------------------------------------------------
# PART 8: DISPLAY TRAIN SCHEDULE
# --------------------------------------------------

print("\n--- TRAIN SCHEDULE ---")

trains = scraper.get_train_schedule()

for train in trains:

    print(
        train["train_no"], "|",
        train["train_name"], "|",
        train["from"], "->",
        train["to"], "|",
        train["duration"]
    )


# --------------------------------------------------
# PART 9: DISPLAY PASSENGER RECORDS
# --------------------------------------------------

print("\n--- PASSENGER RECORDS ---")

passengers = scraper.get_passengers()

for passenger in passengers:

    print(
        "PNR:", passenger["pnr"], "|",
        "Name:", passenger["name"], "|",
        "Class:", passenger["class"], "|",
        "Seat:", passenger["seat"]
    )


# --------------------------------------------------
# PART 10: DISPLAY SEAT AVAILABILITY
# --------------------------------------------------

print("\n--- SEAT AVAILABILITY ---")

seats = scraper.get_seat_availability()

for seat in seats:

    print(
        "Train", seat["train_no"], "-",
        seat["train_name"], "|",
        "SL:", seat["seats_sl"], "|",
        "3A:", seat["seats_3a"], "|",
        "2A:", seat["seats_2a"], "|",
        "1A:", seat["seats_1a"]
    )


# --------------------------------------------------
# PART 11: SAVE TRAIN SCHEDULE IN TXT FILE
# --------------------------------------------------

with open("train_schedule.txt", "w", encoding="utf-8") as file:

    for train in trains:

        file.write(
            train["train_no"] +
            " - " +
            train["train_name"] +
            "\n"
        )

print("\nTrain schedule saved successfully.")


# --------------------------------------------------
# PART 12: READ TRAIN SCHEDULE TXT FILE
# --------------------------------------------------

with open("train_schedule.txt", "r", encoding="utf-8") as file:

    print("\nStored Train Schedule")
    print("=" * 40)

    print(file.read())


# --------------------------------------------------
# PART 13: SAVE TRAIN SCHEDULE IN CSV FILE
# --------------------------------------------------

with open(
    "train_schedule.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "Train Number",
        "Train Name",
        "From",
        "To",
        "Departure",
        "Arrival",
        "Duration"
    ])

    for train in trains:

        writer.writerow([
            train["train_no"],
            train["train_name"],
            train["from"],
            train["to"],
            train["departure"],
            train["arrival"],
            train["duration"]
        ])

print("\nCSV file created successfully.")


# --------------------------------------------------
# PART 14: CLOSE SESSION
# --------------------------------------------------

scraper.session.close()

print("\nAll operations completed successfully!")



# LAB 18 -------------------------------------------------------------------------------------------->>>>>>>>>>>>>>>>>>>>>


import re

class RailwayReservationSystem:

    def __init__(self):
        self.train_name = "Rajdhani Express"
        self.available_seats = 5
        self.passengers = []

    def book_ticket(self, name, pnr, seat, fare):

        passenger = {
            "name": name,
            "pnr": pnr,
            "seat": seat,
            "fare": fare
        }

        self.passengers.append(passenger)

    def validate_ticket(self, pnr, seat):

        pnr_pattern = r'^\d{8}$'
        seat_pattern = r'^[A-Z][0-9]{1,2}$'

        pnr_valid = re.fullmatch(pnr_pattern, pnr)
        seat_valid = re.fullmatch(seat_pattern, seat)
        
        
        return pnr_valid and seat_valid
 
    def allocate_seat(self):
 
        if self.available_seats > 0:
            self.available_seats -= 1
            return "Seat Allocated"
 
        return "No Seats Available"


system = RailwayReservationSystem()


system.book_ticket(
   "Rahul Sharma",
   "43821756",
   "A1",
   1200
)

system.book_ticket(
   "Priya Singh",
   "67934521",
   "A2",
   1200
)

print(system.passengers)


for passenger in system.passengers:

   result = system.validate_ticket(
       passenger["pnr"],
       passenger["seat"])

   print(
       passenger["name"],
       "-",
       result)
   

for passenger in system.passengers:

   print(
       passenger["name"],
       "-",
       system.allocate_seat())
   
   
print(
   "Available Seats :",
   system.available_seats)


for passenger in system.passengers:

    print("=" * 40)

    print("Passenger :", passenger["name"])
    print("PNR       :", passenger["pnr"])
    print("Seat      :", passenger["seat"])
    print("Fare      :", passenger["fare"])

    print("=" * 40)

print("\nBooking Summary")
print("-" * 30)

print(
    "Total Passengers :",
    len(system.passengers))

print(
    "Available Seats :",
    system.available_seats)

if system.available_seats > 0:
    print("Reservation Status : Open")
else:
    print("Reservation Status : Full")
    
    

        
