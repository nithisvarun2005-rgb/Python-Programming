"""Day 14 - Set 1: Support Ticket Queue"""

from dataclasses import dataclass
from collections import Counter, defaultdict
from operator import attrgetter
import heapq


@dataclass
class Ticket:

    ticket_no: int
    user: str
    summary: str
    category: str
    priority: int
    created_at: str
    resolved: bool = False

    def __str__(self):
        return (
            f"T{self.ticket_no} | {self.user} | "
            f"{self.summary} | Priority: {self.priority}"
        )


class UnresolvedTicketIterator:

    def __init__(self, tickets):
        self.tickets = tickets
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):

        while self.index < len(self.tickets):

            ticket = self.tickets[self.index]
            self.index += 1

            if not ticket.resolved:
                return ticket

        raise StopIteration


def remove_duplicates(tickets):

    unique = {}

    for ticket in tickets:

        key = (
            ticket.user.casefold(),
            ticket.summary.strip().casefold()
        )

        if key not in unique:
            unique[key] = ticket

        elif ticket.created_at < unique[key].created_at:
            unique[key] = ticket

    return list(unique.values())


def sort_tickets(tickets):

    return sorted(
        tickets,
        key=lambda ticket: (
            -ticket.priority,
            ticket.created_at,
            ticket.ticket_no
        )
    )


def sort_using_attrgetter(tickets):

    # Stable sorting: apply the least important
    # field first and the most important last.

    result = sorted(
        tickets,
        key=attrgetter("ticket_no")
    )

    result = sorted(
        result,
        key=attrgetter("created_at")
    )

    result = sorted(
        result,
        key=attrgetter("priority"),
        reverse=True
    )

    return result


def create_priority_queue(tickets):

    queue = []

    for ticket in tickets:

        heapq.heappush(
            queue,
            (
                -ticket.priority,
                ticket.created_at,
                ticket.ticket_no,
                ticket
            )
        )

    return queue


def display_ticket_statistics(tickets):

    print("\n--- Tickets Per Category ---")

    category_count = Counter(
        ticket.category for ticket in tickets
    )

    for category, count in category_count.items():
        print(f"{category}: {count}")

    print("\n--- Tickets Per User ---")

    user_count = defaultdict(int)

    for ticket in tickets:
        user_count[ticket.user] += 1

    for user, count in sorted(user_count.items()):
        print(f"{user}: {count}")


def main():

    print("=" * 65)
    print("SUPPORT TICKET QUEUE")
    print("=" * 65)

    tickets = [

        Ticket(101, "Asha", "Login failure", "Technical", 5, "2026-10-14 09:00"),
        Ticket(102, "Ravi", "Payment issue", "Billing", 4, "2026-10-14 09:05"),
        Ticket(103, "Meena", "Password reset", "Technical", 3, "2026-10-14 09:10"),
        Ticket(104, "Kiran", "Refund request", "Billing", 2, "2026-10-14 09:15"),
        Ticket(105, "Asha", "Login failure", "Technical", 5, "2026-10-14 09:20"),
        Ticket(106, "Arun", "Network issue", "Technical", 4, "2026-10-14 09:25"),
        Ticket(107, "Nila", "Account locked", "Security", 5, "2026-10-14 09:30"),
        Ticket(108, "Ravi", "Slow application", "Technical", 2, "2026-10-14 09:35"),
        Ticket(109, "Diya", "Invoice error", "Billing", 3, "2026-10-14 09:40"),
        Ticket(110, "Vijay", "Service request", "General", 1, "2026-10-14 09:45"),

        Ticket(111, "Meena", "Password reset", "Technical", 3, "2026-10-14 09:50"),
        Ticket(112, "Arun", "Email not working", "Technical", 4, "2026-10-14 09:55"),
        Ticket(113, "Kavin", "Refund delay", "Billing", 3, "2026-10-14 10:00"),
        Ticket(114, "Nila", "Account locked", "Security", 5, "2026-10-14 10:05"),
        Ticket(115, "Priya", "Profile update", "General", 1, "2026-10-14 10:10"),
        Ticket(116, "Ravi", "Payment issue", "Billing", 4, "2026-10-14 10:15"),
        Ticket(117, "Surya", "Server down", "Technical", 5, "2026-10-14 10:20"),
        Ticket(118, "Divya", "Access denied", "Security", 4, "2026-10-14 10:25"),
        Ticket(119, "Manoj", "Report error", "Technical", 2, "2026-10-14 10:30"),
        Ticket(120, "Asha", "Update profile", "General", 1, "2026-10-14 10:35"),

        Ticket(121, "Kiran", "Refund request", "Billing", 2, "2026-10-14 10:40"),
        Ticket(122, "Hari", "Database issue", "Technical", 5, "2026-10-14 10:45"),
        Ticket(123, "Sita", "Password reset", "Technical", 3, "2026-10-14 10:50"),
        Ticket(124, "Arun", "Network issue", "Technical", 4, "2026-10-14 10:55"),
        Ticket(125, "Naveen", "Payment failed", "Billing", 5, "2026-10-14 11:00"),
        Ticket(126, "Priya", "Profile update", "General", 1, "2026-10-14 11:05"),
        Ticket(127, "Ramesh", "Security alert", "Security", 5, "2026-10-14 11:10"),
        Ticket(128, "Diya", "Invoice error", "Billing", 3, "2026-10-14 11:15"),
        Ticket(129, "Vijay", "Service request", "General", 1, "2026-10-14 11:20"),
        Ticket(130, "Surya", "Server down", "Technical", 5, "2026-10-14 11:25")
    ]

    print("\n--- 1. Original Tickets ---")

    print("Total tickets:", len(tickets))

    for ticket in tickets:
        print(ticket)

    unique_tickets = remove_duplicates(tickets)

    print("\n--- 2. Duplicate Removal ---")

    print("Original tickets:", len(tickets))
    print("Unique tickets:", len(unique_tickets))
    print("Duplicates removed:", len(tickets) - len(unique_tickets))

    for ticket in unique_tickets:
        print(ticket)

    print("\n--- 3. Sorting Using Key Function ---")

    sorted_tickets = sort_tickets(unique_tickets)

    for ticket in sorted_tickets:
        print(ticket)

    print("\n--- 4. Sorting Using attrgetter ---")

    attr_sorted = sort_using_attrgetter(unique_tickets)

    for ticket in attr_sorted:
        print(ticket)

    print(
        "\nBoth sorting methods produce the same result:",
        sorted_tickets == attr_sorted
    )


    print("\n--- 5. Priority Queue Using heapq ---")

    queue = create_priority_queue(unique_tickets)

    print("Serving tickets in priority order:")

    while queue:

        priority, created_at, ticket_no, ticket = heapq.heappop(queue)

        print(
            f"Serving Ticket {ticket_no} | "
            f"Priority: {-priority} | "
            f"Created: {created_at}"
        )


    print("\n--- 6. Collection Statistics ---")

    display_ticket_statistics(unique_tickets)


    print("\n--- 7. Custom Iterator ---")

    for ticket in unique_tickets:
        if ticket.ticket_no % 3 == 0:
            ticket.resolved = True

    iterator = UnresolvedTicketIterator(unique_tickets)

    print("Unresolved tickets:")

    for ticket in iterator:
        print(ticket)

    print("\nAssignment completed successfully.")


if __name__ == "__main__":
    main()

