class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self,name):
        self.name = name
        self.friends = []  #list of friends connected to

    def add_friend(self, friend):
        if friend is self:
            return
        if friend not in self.friends:
            self.friends.append(friend)


class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    def __init__(self):
        self.people = {} #Dictionary where keys are names and values are Person instances

    def add_person(self, name):
        if name not in self.people:
            self.people[name] = Person(name)

    def add_friendship(self, person1_name, person2_name):
        "add bidirectional connection between friends"

        if person1_name in self.people and person2_name in self.people:
            person1 = self.people[person1_name]
            person2 = self.people[person2_name]

            person1.add_friend(person2)
            person2.add_friend(person1)
        else:
            print(f"error: one or both cities dont exist")

    
    def print_network(self) -> None:
        # Print each person and a comma-separated list of friend names
        for name, person in self.people.items():
            # Optional: sort for deterministic output
            friends_str = ", ".join(sorted(f.name for f in person.friends))
            print(f"{name}: {friends_str}")
        


    

    



# Test your code here
network = SocialNetwork()

network.add_person("Alex")
network.add_person("Jordan")
network.add_person("Morgan")

network.add_friendship("Alex", "Jordan")
network.add_friendship("Alex", "Morgan")

network.print_network()


'''

A graph is the right structure to represent a social network because it naturally models relationships between people as nodes and bidirectional edges,
 allowing any person to connect with any number of others in a flexible, non-hierarchical way. Unlike a list, which only supports one-dimensional relationships, or a tree, which enforces a strict parent-child hierarchy,
  a graph can represent the complex web of mutual friendships that exist in real life. When adding friends, the graph structure makes it easy to create two-way connections efficiently without duplicating entire datasets. However, maintaining and printing the network can become more computationally expensive as the number of people and connections grows,
   since each person’s list of friends must be traversed individually. Overall, the graph offers the best balance of flexibility and accuracy for modeling dynamic, interconnected social systems.




'''