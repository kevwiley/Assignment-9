class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name):
        self.name = name
        self.friends = [] #creates adjaceny list

    def add_friend(self, friend):
        if friend not in self.friends: #checks if friend is in list already and adds if not
            self.friends.append(friend)


class SocialNetwork:

    def __init__(self):
        self.people = {}

    def add_person(self, name):
        if name not in self.people:
            self.people[name] = Person(name) #stores in dictionary
        else:
            print("Name already in network")

    def add_friendship(self, person_1_name, person_2_name): #creates friendship between two people for both
        if person_1_name in self.people and person_2_name in self.people: #makes sure name is in list
            person_1 = self.people[person_1_name]
            person_2 = self.people[person_2_name]
            person_1.add_friend(person_2)
            person_2.add_friend(person_1)
        else:
            if person_1_name not in self.people: #handles name not being in list
                print(f"{person_1_name} does not exist in list")
            else:
                print(f"{person_2_name} does not exist in list")

    def print_network(self):
        for person_name, person_obj in self.people.items():
            friend_names = [friend.name for friend in person_obj.friends] #creates list of friendships by name

            if friend_names:
                friends_list = ", ".join(friend_names) #joins the names with commas
                print(f"{person_name} is friends with: {friends_list}")
            
            else:
                print(f"{person_name} has no friends")



# Test your code here

network = SocialNetwork()

network.add_person("Alex")
network.add_person("Jordan") 
network.add_person("Morgan")
network.add_person("Taylor")
network.add_person("Casey")
network.add_person("Riley")


# Create friendships
network.add_friendship("Alex", "Jordan")
network.add_friendship("Alex", "Morgan")
network.add_friendship("Jordan", "Taylor")
network.add_friendship("Jordan", "Johnny") # "Friendship not created. Johnny doesn't exist!"
network.add_friendship("Morgan", "Casey")
network.add_friendship("Taylor", "Riley")
network.add_friendship("Casey", "Riley")
network.add_friendship("Morgan", "Riley")
network.add_friendship("Alex", "Taylor")

network.print_network()
'''
Alex is friends with: Jordan, Morgan, Taylor
Jordan is friends with: Alex, Taylor
Morgan is friends with: Alex, Casey, Riley
Taylor is friends with: Jordan, Riley, Alex
Casey is friends with: Morgan, Riley
Riley is friends with: Taylor, Casey, Morgan 
'''