from flight_registry import FlightRegistry
from flight_record import *
from runway_scheduler import RunwayScheduler

from registry import reg
runways = {
    "R1": RunwayScheduler("R1"),
    "R2": RunwayScheduler("R2"),
    "R3": RunwayScheduler("R3"),
    "R4": RunwayScheduler("R4"),
    "R5": RunwayScheduler("R5")
}

def reset_states():
    reg.__init__()
    runways.clear()
    runways.update({
        "R1": RunwayScheduler("R1"),
        "R2": RunwayScheduler("R2"),
        "R3": RunwayScheduler("R3"),
        "R4": RunwayScheduler("R4"),
        "R5": RunwayScheduler("R5"),
    })

def load_csv(file_name):
    reset_states()
    file = open(file_name, 'r')
    file.readline()

    for line in file:
        record_arr = line.split(",")
        record = FlightRecord(record_arr[0], record_arr[1], record_arr[2], record_arr[3], record_arr[4], record_arr[5], record_arr[6], record_arr[7], record_arr[8])
        reg.insert(record)
        runway = record_arr[4]
        runways[runway].insert(record_arr[5], record_arr[6], record_arr[0])

    file.close()

def print_options():
    print(f"1. LOAD 2. LIST_RUNWAY")
    print(f"3. FIND 4. ADD")
    print(f"5. CANCEL 6. RESCHEDULE")
    print(f"7. CHECK_CONFLICT 8. RUNWAY_CLOSURE")
    print(f"9. EMERGENCY_INSERT 10. MASS_CANCEL")
    print(f"11. SORT_PRIORITY 12. SORT_ID")
    print(f"13. STATS")

print_options()
c = input("Please enter the number of the function you want to run, or run a command: ")

while c.lower() != "exit":
    c = c.lower()

    if c == "1":
        file_name = input("Enter the name of the file you want to load (.csv): ")
        try:
            load_csv(file_name)
            reg.print_table()
        except FileNotFoundError:
            print("File not found")
        
        runways["R1"].inorder_traverse(runways["R1"].root)

    elif c == "2":
        runway = input("Which runway do you want to view: ")
        if runway in runways:
            runways[runway].inorder_traverse(runways[runway].root)
        else:
            print(f"Runway {runway} does not exist")

    elif c == "3":
        flight_id = input("Enter the flight ID you want to find: ")
        res = reg.lookup(flight_id)
        res["record"].print_record()

    elif c == "4":
        flight_id = input("Enter flight ID: ")
        airline = input("Enter airline: ")
        origin = input("Enter origin: ")
        destination = input("Enter destination: ")
        runway = input("Enter runway (R1-R5): ")
        start_time = input("Enter start time: ")
        end_time = input("Enter end time: ")
        priority = int(input("Enter priority (1-3): "))
        status = input("Enter status: ")

        if runway not in runways:
            print(f"Runway {runway} does not exist.")
        else:
            record = FlightRecord(flight_id, airline, origin, destination, runway, start_time, end_time, priority, status)
            reg.insert(record)
            runways[runway].insert(start_time, end_time, flight_id)

    elif c == "5":
        flight_id = input("Enter the flight ID of the flight you want to cancel: ")
        reg.cancel_flight(flight_id)
        res = reg.lookup(flight_id)
        flight = res["record"]
        runway = flight.runway
        runways[runway].delete(flight.start_time, flight_id)

    elif c == "6":
        flight_id = input("Enter the flight ID you want to reschedule: ")
        res = reg.lookup(flight_id)

        if not res["success"]:
            print(f"Flight {flight_id} was not found in the registry.")
        else:
            old_record = res["record"]
            new_start_time = input("Enter new start time: ")
            new_end_time = input("Enter new end time: ")

            airline = old_record.airline
            origin = old_record.origin
            destination = old_record.destination 
            runway = old_record.runway
            priority = old_record.priority
            old_start_time = old_record.start_time

            runways[runway].delete(old_start_time, flight_id)
            reg.delete(flight_id)

            updated_record = FlightRecord(flight_id, airline, origin, destination, runway, new_start_time, new_end_time, priority, "DELAYED")
            updated_record.original_start_time = old_start_time

            reg.insert(updated_record)
            bst_res = runways[runway].insert(new_start_time, new_end_time, flight_id)

    elif c == "7":
        runway = input("Enter the runway you want to check for a conflict: ")
        start_time = input("Enter the start of the time range you want to check: ")
        end_time = input("Enter the end of the time range you want to check: ")
        runways[runway].check_conflict(start_time, end_time)

    elif c == "8":
        runway = input("Enter the runway you want to close: ")
        start_time = input("Enter the start of the time range you want to close: ")
        end_time = input("Enter the end of the time range you want to close: ")
        runways[runway].mass_closure(start_time,end_time)

    elif c == "9":
        print(f"EMERGENCY INSERT: Inserting flight EM90001, airline EM, origin JFK, destination BOS, runway R1, start 2026-11-27 09:00, end 09:05, priority 1.")
        record = None
        if runways["R1"].check_conflict("2026-11-27 09:00", "2026-11-27 09:05"):
            print(f"Conflict found at 2026-11-27 09:00")
            time_delay = 300 
            start = convert_time("2026-11-27 09:00")
            end = convert_time("2026-11-27 09:05")
            while runways["R1"].check_conflict(start+time_delay, end+time_delay):
                time_delay += 300
            
            start_time = datetime.fromtimestamp(start+time_delay)
            start_time = start_time.strftime("%Y-%m-%d %H:%M")
            end_time = datetime.fromtimestamp(end+time_delay)
            end_time = end_time.strftime("%Y-%m-%d %H:%M")

            print(f"Found empty spot at {start_time} - {end_time}, adding flight")

            record = FlightRecord("EM90001", "EM", "JFK", "BOS", "R1",  start_time, end_time, 1, "SCHEDULED")
        else:
            record = FlightRecord("EM90001", "EM", "JFK", "BOS", "R1", "2026-11-27 09:00" , "2026-11-27 09:05", 1, "SCHEDULED")
        
        runways["R1"].insert(record.start_time, record.end_time, "EM90001")
        reg.insert(record)

    elif c == "10":
        start_time = input("Enter the start of the range you want to cancel: ")
        end_time = input("Enter the end of the range you want to cancel: ")
        for runway in runways:
            runways[runway].mass_cancel(start_time, end_time)

    elif c == "11":
        print("Sorting flights by priority")
        flights = reg.counting_sort_by_priority(reg.get_flights())
        for flight in flights:
            flight.print_record() 

    elif c == "12":
            print("Sorting flights by ID")
            flights = reg.radix_sort_by_id(reg.get_flights())
            for flight in flights:
                flight.print_record() 

    elif c == "13":
        reg.print_table()
        for runway in runways:
            print(f"Printing runway: {runway}")
            runways[runway].inorder_traverse(runways[runway].root)

    else:
        uinput = c.split(" ")
        command = uinput[0].lower()
        if command == "load":
            file_name = uinput[1]
            try:
                load_csv(file_name)
                reg.print_table()
            except FileNotFoundError:
                print("File not found")
                
        elif command == "list_runway":
            runway = uinput[1].upper()
            if runway in runways:
                runways[runway].inorder_traverse(runways[runway].root)
            else:
                print(f"Runway {runway} does not exist")

        elif command == "find":
            flight_id = uinput[1].upper()
            res = reg.lookup(flight_id)
            if res["success"]:
                res["record"].print_record()
            else:
                print(f"Flight {flight_id} not found")

        elif command == "add":
            flight_id = uinput[1].upper()
            airline = uinput[2].upper()
            origin = uinput[3].upper()
            destination = uinput[4].upper()
            runway = uinput[5].upper()
            start_time = f"{uinput[6]} {uinput[7]}"
            end_time = f"{uinput[8]} {uinput[9]}"
            priority = int(uinput[10])
            status = uinput[11].upper() if len(uinput) > 11 else "SCHEDULED"

            if runway not in runways:
                print(f"Runway {runway} does not exist.")
            else:
                record = FlightRecord(flight_id, airline, origin, destination, runway, start_time, end_time, priority, status)
                reg.insert(record)
                runways[runway].insert(start_time, end_time, flight_id)
                print(f"Added flight {flight_id} to {runway}")

        elif command == "cancel":
            flight_id = uinput[1].upper()
            res = reg.lookup(flight_id)
            if not res["success"]:
                print(f"Flight {flight_id} not found")
            else:
                flight = res["record"]
                reg.cancel_flight(flight_id)
                runways[flight.runway].delete(flight.start_time, flight_id)
                print(f"Cancelled flight {flight_id}")

        elif command == "reschedule":
            flight_id = uinput[1].upper()
            res = reg.lookup(flight_id)
            if not res["success"]:
                print(f"Flight {flight_id} was not found in the registry.")
            else:
                old_record = res["record"]
                new_start_time = f"{uinput[2]} {uinput[3]}"
                new_end_time = f"{uinput[4]} {uinput[5]}"

                runway = old_record.runway
                old_start_time = old_record.start_time

                runways[runway].delete(old_start_time, flight_id)
                reg.delete(flight_id)

                updated_record = FlightRecord(
                    flight_id, old_record.airline, old_record.origin, old_record.destination,
                    runway, new_start_time, new_end_time, old_record.priority, "DELAYED"
                )
                updated_record.original_start_time = getattr(old_record, "original_start_time", old_start_time)

                reg.insert(updated_record)
                runways[runway].insert(new_start_time, new_end_time, flight_id)
                print(f"Rescheduled {flight_id} to {new_start_time} - {new_end_time}")

        elif command == "check_conflict":
            runway = uinput[1].upper()
            start_time = f"{uinput[2]} {uinput[3]}"
            end_time = f"{uinput[4]} {uinput[5]}"
            if runway not in runways:
                print(f"Runway {runway} does not exist.")
            else:
                conflict = runways[runway].check_conflict(start_time, end_time)
                print(f"Conflict on {runway} [{start_time}, {end_time}): {conflict}")

        elif command == "runway_closure":
            runway = uinput[1].upper()
            start_time = f"{uinput[2]} {uinput[3]}"
            end_time = f"{uinput[4]} {uinput[5]}"
            if runway not in runways:
                print(f"Runway {runway} does not exist.")
            else:
                runways[runway].mass_closure(start_time, end_time)

        elif command == "emergency_insert":
            print(f"EMERGENCY INSERT: Inserting flight EM90001, airline EM, origin JFK, destination BOS, runway R1, start 2026-11-27 09:00, end 09:05, priority 1.")
            record = None
            if runways["R1"].check_conflict("2026-11-27 09:00", "2026-11-27 09:05"):
                print(f"Conflict found at 2026-11-27 09:00")
                time_delay = 300 
                start = convert_time("2026-11-27 09:00")
                end = convert_time("2026-11-27 09:05")
                while runways["R1"].check_conflict(start+time_delay, end+time_delay):
                    time_delay += 300
                
                start_time = datetime.fromtimestamp(start+time_delay)
                start_time = start_time.strftime("%Y-%m-%d %H:%M")
                end_time = datetime.fromtimestamp(end+time_delay)
                end_time = end_time.strftime("%Y-%m-%d %H:%M")
    
                print(f"Found empty spot at {start_time} - {end_time}, adding flight")
    
                record = FlightRecord("EM90001", "EM", "JFK", "BOS", "R1",  start_time, end_time, 1, "SCHEDULED")
            else:
                record = FlightRecord("EM90001", "EM", "JFK", "BOS", "R1", "2026-11-27 09:00" , "2026-11-27 09:05", 1, "SCHEDULED")
            
            runways["R1"].insert(record.start_time, record.end_time, "EM90001")
            reg.insert(record)

        elif command == "mass_cancel":
            start_time = f"{uinput[1]} {uinput[2]}"
            end_time = f"{uinput[3]} {uinput[4]}"
            for runway in runways:
                runways[runway].mass_cancel(start_time, end_time)

        elif command == "sort_priority":
            print("Sorting flights by priority")
            flights = reg.counting_sort_by_priority(reg.get_flights())
            for flight in flights:
                flight.print_record()

        elif command == "sort_id":
            print("Sorting flights by ID")
            flights = reg.radix_sort_by_id(reg.get_flights())
            for flight in flights:
                flight.print_record()

        elif command == "stats":
            reg.print_table()
            for runway in runways:
                print(f"Printing runway: {runway}")
                runways[runway].inorder_traverse(runways[runway].root)



    print_options()
    c = input("Please enter the number of the function you want to run, or type a command: ")

