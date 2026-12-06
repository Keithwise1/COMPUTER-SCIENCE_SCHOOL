class Tower:
    def __init__(self):
        self.terminate = 1  # The base case: when we have only one disc to move

    def print_move(self, source, destination):
        print(f"{source} -> {destination}")  # Print the move from source to destination

    def move(self, disc, source, destination, auxiliary):
        if disc == self.terminate:  # If there's only one disc left
            self.print_move(source, destination)  # Directly move it
        else:
            # Move the top n-1 discs from source to auxiliary, using destination as a temporary peg
            self.move(disc - 1, source, auxiliary, destination)
            self.print_move(source, destination)  # Move the nth disc from source to destination
            # Move the n-1 discs from auxiliary to destination, using source as a temporary peg
            self.move(disc - 1, auxiliary, destination, source)

# Create Tower object and solve for 3 discs
t = Tower()
t.move(3, 'A', 'B', 'C')  # Move 3 discs from peg A to peg B using peg C as auxiliary
