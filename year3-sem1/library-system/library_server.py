import Pyro4
from book_catalog import BookCatalog
from member_manager import MemberManager
from issue_service import IssueService

daemon = Pyro4.Daemon()
ns = Pyro4.locateNS()

catalog_uri = daemon.register(BookCatalog())
member_uri = daemon.register(MemberManager())
issue_uri = daemon.register(IssueService())

ns.register("library.catalog", catalog_uri)
ns.register("library.members", member_uri)
ns.register("library.issues", issue_uri)

print("Library server is ready...")
daemon.requestLoop()
