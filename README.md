# Commands:
- LOAD: clears everything (registry and all 5 runways) and loads the csv file. Loading again resets everything.
- LIST_RUNWAY: prints all the flights of one runway in order of start time.
- FIND: looks for the flight in the registry and prints its record.
- ADD: adds a flight to the registry and to the tree of its runway. Status is SCHEDULED if it is not given.
- CANCEL: sets the status to CANCELLED and removes the flight from its runway tree. The record stays in the registry.
- RESCHEDULE: moves the flight to the new times on the same runway and sets the status to DELAYED.
- CHECK_CONFLICT: prints True or False if there is a flight on that runway during the time range. A flight that ends exactly when the range starts is not a conflict.
- RUNWAY_CLOSURE: closes a runway for the time range and tries to move the flights that were in it to after the closure.
- EMERGENCY_INSERT: adds flight EM90001 (EM, JFK to BOS, R1, 2026-11-27 09:00 to 09:05, priority 1). If there is a conflict it moves it forward 5 minutes at a time until the slot is free. It has no arguments.
- MASS_CANCEL: cancels all the flights in the time range on all runways.
- SORT_PRIORITY: prints all flights sorted by priority (counting sort).
- SORT_ID: prints all flights sorted by flight id (radix sort).
- STATS: prints the state of the hash table and then every runway.

# Syntax
| Command | Syntax |
|---------|--------|
| LOAD | `LOAD <file_name.csv>` |
| LIST_RUNWAY | `LIST_RUNWAY <R1-R5>` |
| FIND | `FIND <flight_id>` |
| ADD | `ADD <flight_id> <airline> <origin> <destination> <R1-R5> <YYYY-MM-DD> <HH:MM> <YYYY-MM-DD> <HH:MM> <priority 1-3> [status]` |
| CANCEL | `CANCEL <flight_id>` |
| RESCHEDULE | `RESCHEDULE <flight_id> <YYYY-MM-DD> <HH:MM> <YYYY-MM-DD> <HH:MM>` |
| CHECK_CONFLICT | `CHECK_CONFLICT <R1-R5> <YYYY-MM-DD> <HH:MM> <YYYY-MM-DD> <HH:MM>` |
| RUNWAY_CLOSURE | `RUNWAY_CLOSURE <R1-R5> <YYYY-MM-DD> <HH:MM> <YYYY-MM-DD> <HH:MM>` |
| EMERGENCY_INSERT | `EMERGENCY_INSERT` |
| MASS_CANCEL | `MASS_CANCEL <YYYY-MM-DD> <HH:MM> <YYYY-MM-DD> <HH:MM>` |
| SORT_PRIORITY | `SORT_PRIORITY` |
| SORT_ID | `SORT_ID` |
| STATS | `STATS` |

## Examples
 
    LOAD airport_flights.csv
    FIND B610505
    LIST_RUNWAY R1
    CHECK_CONFLICT R1 2026-11-27 09:00 2026-11-27 09:05
    ADD X1000 AA JFK BOS R2 2026-11-27 23:00 2026-11-27 23:05 2
    RESCHEDULE X1000 2026-11-27 23:10 2026-11-27 23:15
    RUNWAY_CLOSURE R1 2026-11-27 09:00 2026-11-27 11:00
    MASS_CANCEL 2026-11-27 14:00 2026-11-27 15:00
    STATS
