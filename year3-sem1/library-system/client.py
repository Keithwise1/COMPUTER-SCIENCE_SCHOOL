import Pyro4
import threading


ns = Pyro4.locateNS()
catalog_uri = ns.lookup("library.catalog")
member_uri = ns.lookup("library.members")
issue_uri = ns.lookup("library.issues")


catalog = Pyro4.Proxy(catalog_uri)
members = Pyro4.Proxy(member_uri)
issues = Pyro4.Proxy(issue_uri)


print("Books:", catalog.list_books())


def register_member_async(name):
    result = members.register_member(name)
    print("Member registration result (async):", result)


print("Registering member asynchronously...")
thread = threading.Thread(target=register_member_async, args=("Alice",))
thread.start()


print("You can do other work here...")


thread.join()


print("Members:", members.list_members())


try:
    print(issues.issue_book(1, 1))
    print(issues.return_book(1, 1))
except Exception as e:
    print(" Error:", e)
