"""
Lagos Tech Week - Event Registration System

A 3-day conference at Landmark Centre, Victoria Island.
Manages attendee registration and session sign-ups.

Phase 1: Attendee and Session classes
Phase 2: Registration functions
Phase 3: CSV persistence, event summary and main menu
"""

import csv

VALID_TICKETS = ("Regular", "VIP")
FIELDNAMES = ["name", "email", "phone", "ticket_type"]


# ---------------------------------------------------------------------------
# Phase 1 - Classes
# ---------------------------------------------------------------------------

class Attendee:
    """A person registered for Lagos Tech Week."""

    total_registered = 0  # class attribute: counts every Attendee created

    def __init__(self, name, email, phone, ticket_type):
        if ticket_type not in VALID_TICKETS:
            raise ValueError("ticket_type must be 'Regular' or 'VIP'.")
        self.name = name
        self.email = email
        self.phone = phone
        self.ticket_type = ticket_type
        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) \u2014 {self.ticket_type}"

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "ticket_type": self.ticket_type,
        }


class Session:
    """A conference session with limited seats."""

    def __init__(self, title, speaker, capacity):
        self.title = title
        self.speaker = speaker
        self.capacity = capacity
        self.attendees = []  # list of attendee emails

    def __str__(self):
        return (f"{self.title} by {self.speaker} \u2014 "
                f"{len(self.attendees)}/{self.capacity} seats taken")

    def is_full(self):
        return len(self.attendees) >= self.capacity

    def available_seats(self):
        return self.capacity - len(self.attendees)

    def add_attendee(self, attendee):
        """Add an attendee's email. Returns True on success, else False."""
        if attendee.email in self.attendees:
            print(f"Cannot sign up: {attendee.name} is already in '{self.title}'.")
            return False
        if self.is_full():
            print(f"Cannot sign up: '{self.title}' is full.")
            return False
        self.attendees.append(attendee.email)
        return True

    def remove_attendee(self, email):
        """Remove an email. Returns True if removed, False if not found."""
        if email in self.attendees:
            self.attendees.remove(email)
            return True
        return False


# ---------------------------------------------------------------------------
# Phase 2 - Registration functions
# ---------------------------------------------------------------------------

def register_attendee(attendees):
    """Collect details via input(), create an Attendee and store it."""
    name = input("Full name: ").strip()
    email = input("Email: ").strip().lower()
    phone = input("Phone: ").strip()
    ticket = input("Ticket type (Regular/VIP): ").strip().capitalize()
    if ticket == "Vip":
        ticket = "VIP"

    if not name or not email or not phone:
        print("Name, email and phone are all required.")
        return None
    if "@" not in email:
        print("That does not look like a valid email address.")
        return None
    if email in attendees:
        print(f"An attendee with the email {email} is already registered.")
        return None
    if ticket not in VALID_TICKETS:
        print("Ticket type must be 'Regular' or 'VIP'.")
        return None

    attendee = Attendee(name, email, phone, ticket)
    attendees[email] = attendee
    print(f"Registered: {attendee}")
    return attendee


def sign_up_for_session(attendees, sessions):
    """Ask for an email and a session title, then sign the attendee up."""
    email = input("Attendee email: ").strip().lower()
    if email not in attendees:
        print("No attendee found with that email. Please register first.")
        return False

    print("\nAvailable sessions:")
    for session in sessions.values():
        print(f"  - {session}")

    title_input = input("\nSession title: ").strip().lower()
    session = next(
        (s for title, s in sessions.items() if title.lower() == title_input),
        None,
    )
    if session is None:
        print("Session not found. Please type the title exactly as listed.")
        return False

    if session.add_attendee(attendees[email]):
        print(f"{attendees[email].name} signed up for '{session.title}'.")
        return True
    return False


def search_attendee(attendees, query):
    """Case-insensitive partial match on name or email."""
    query = query.strip().lower()
    return [
        a for a in attendees.values()
        if query in a.name.lower() or query in a.email.lower()
    ]


def find_attendee_sessions(sessions, email):
    """Return the titles of all sessions the attendee is signed up for."""
    return [title for title, s in sessions.items() if email in s.attendees]


# ---------------------------------------------------------------------------
# Phase 3 - Persistence, report and menu
# ---------------------------------------------------------------------------

def save_attendees(attendees, filename="attendees.csv"):
    """Write all attendees to a CSV file using csv.DictWriter."""
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for attendee in attendees.values():
            writer.writerow(attendee.to_dict())


def load_attendees(filename="attendees.csv"):
    """Read the CSV and return an email -> Attendee dict."""
    attendees = {}
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    attendee = Attendee(
                        row["name"], row["email"], row["phone"], row["ticket_type"]
                    )
                except (KeyError, ValueError):
                    print(f"Skipping invalid row: {row}")
                    continue
                attendees[attendee.email] = attendee
    except FileNotFoundError:
        return {}
    return attendees


def event_summary(sessions, attendees):
    """Print a formatted report of sessions and headline numbers."""
    line = "=" * 64
    print(f"\n{line}")
    print("LAGOS TECH WEEK - EVENT SUMMARY".center(64))
    print(line)
    print(f"{'Session':<28}{'Speaker':<20}{'Enrolment':<12}")
    print("-" * 64)

    total_signups = 0
    for session in sessions.values():
        taken = len(session.attendees)
        total_signups += taken
        enrolment = f"{taken}/{session.capacity} seats"
        flag = " [FULL]" if session.is_full() else ""
        print(f"{session.title:<28}{session.speaker:<20}{enrolment:<12}{flag}")

    vip_count = sum(1 for a in attendees.values() if a.ticket_type == "VIP")
    print("-" * 64)
    print(f"Total registered attendees : {len(attendees)}")
    print(f"Total session sign-ups     : {total_signups}")
    print(f"VIP attendees              : {vip_count}")
    print(f"{line}\n")


def create_sessions():
    """Create the starting sessions (different speakers and capacities)."""
    session_list = [
        Session("Intro to AI", "Dr. Bello", 30),
        Session("Fintech in Africa", "Chioma Eze", 25),
        Session("Cybersecurity Basics", "Tunde Adeyemi", 20),
        Session("Building with Blockchain", "Ngozi Obi", 3),
    ]
    return {s.title: s for s in session_list}


def print_menu():
    print("LAGOS TECH WEEK - REGISTRATION")
    print("1) Register Attendee")
    print("2) Sign Up for Session")
    print("3) Search Attendee")
    print("4) Event Summary")
    print("5) Save & Exit")


def main():
    attendees = load_attendees()
    sessions = create_sessions()
    print(f"Loaded {len(attendees)} attendee(s) from file.\n")

    while True:
        print_menu()
        try:
            choice = int(input("Choose an option (1-5): ").strip())
        except ValueError:
            print("Please enter a number between 1 and 5.\n")
            continue
        except (EOFError, KeyboardInterrupt):
            print("\nInput closed. Saving and exiting.")
            save_attendees(attendees)
            break

        try:
            if choice == 1:
                register_attendee(attendees)
            elif choice == 2:
                sign_up_for_session(attendees, sessions)
            elif choice == 3:
                query = input("Search by name or email: ").strip()
                results = search_attendee(attendees, query)
                if not results:
                    print("No matching attendees found.")
                for a in results:
                    booked = find_attendee_sessions(sessions, a.email)
                    print(f"  {a}")
                    print(f"    Sessions: {', '.join(booked) if booked else 'None'}")
            elif choice == 4:
                event_summary(sessions, attendees)
            elif choice == 5:
                save_attendees(attendees)
                print("Attendees saved. Goodbye!")
                break
            else:
                print("Invalid option. Choose a number from 1 to 5.")
        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted. Returning to menu.")
        except OSError as err:
            print(f"File error: {err}")
        print()


if __name__ == "__main__":
    main()
