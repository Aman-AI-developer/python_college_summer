#Question- Write a program to Create ticket booking system.
class Ticket:
    def __init__(self, ticket_id, event_name, seat_number):
        self.ticket_id = ticket_id
        self.event_name = event_name
        self.seat_number = seat_number

class TicketBookingSystem:
    def __init__(self):
        self.tickets = []

    def book_ticket(self, ticket):
        self.tickets.append(ticket)

    def cancel_ticket(self, ticket):
        self.tickets.remove(ticket)

    def display_tickets(self):
        for ticket in self.tickets:
            print(f"Ticket ID: {ticket.ticket_id}, Event: {ticket.event_name}, Seat: {ticket.seat_number}")