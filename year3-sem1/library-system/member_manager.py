import Pyro4

@Pyro4.expose
class MemberManager:
    def __init__(self):
        self.members = {}
        self.next_id = 1

    def register_member(self, name):
        mid = self.next_id
        self.members[mid] = name
        self.next_id += 1
        return f"Member '{name}' registered with ID {mid}"

    def list_members(self):
        return self.members

