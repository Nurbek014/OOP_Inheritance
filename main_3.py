class User:
    def __init__(self, name, username, followers, following):
        self.name = name
        self.username = username
        self.followers = followers
        self.following = following

    def follow(self, user):
        if user not in self.following:
            self.following.append(user)

    def unfollow(self, user):
        if user in self.following:
            self.following.remove(user)

    def remove_follower(self, user):
        if user in self.followers:
            self.followers.remove(user)


u1 = User("Ali", "ali_01", ["hasan"], [])
u1.follow("hasan")
u1.unfollow("hasan")
u1.follow("hasan")
u1.remove_follower("hasan")

print(u1.name, u1.username, u1.followers, u1.following)
