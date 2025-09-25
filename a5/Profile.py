"""
this module contains two classes
profile and post
"""
import json
import time
from pathlib import Path


class DsuFileError(Exception):
    """
    DsuFileError is a custom exception handler that
    you should catch in your own code. It is raised
    when attempting to load or save Profile objects
    to file the system.

    """
    pass


class DsuProfileError(Exception):
    """
    DsuProfileError is a custom exception handler that
    you should catch in your own code. It is raised when
    attempting to deserialize a dsu file to a Profile object.

    """
    pass


class Post(dict):
    """

    The Post class is responsible for working with individual user
    posts. It currently supports two features: A timestamp property
    that is set upon instantiation and when the entry object is set
    and an entry property that stores the post message.

    """
    def __init__(self, entry: str = None, timestamp: float = 0):
        self._timestamp = timestamp
        self.set_entry(entry)

        # Subclass dict to expose Post properties for serialization
        # Don't worry about this!
        dict.__init__(self, entry=self._entry, timestamp=self._timestamp)

    def set_entry(self, entry):
        """
        set the entry to entry in the user post
        """
        self._entry = entry
        dict.__setitem__(self, 'entry', entry)

        # If timestamp has not been set, generate a new from time module
        if self._timestamp == 0:
            self._timestamp = time.time()

    def get_entry(self):
        """
        return the entry
        """
        return self._entry

    def set_time(self, time: float):
        self._timestamp = time
        dict.__setitem__(self, 'timestamp', time)

    def get_time(self):
        return self._timestamp

    entry = property(get_entry, set_entry)
    timestamp = property(get_time, set_time)


class Profile:
    """
    The Profile class exposes the properties required to
    join an ICS 32 DSU server. You will need to use this
    class to manage the information provided by each new
    user created within your program for a2.

    """

    def __init__(self, dsuserver=None, username=None, password=None):
        self.dsuserver = dsuserver  # REQUIRED
        self.username = username  # REQUIRED
        self.password = password  # REQUIRED
        self.bio = ''             # OPTIONAL
        self._posts = []          # OPTIONAL
        self.messages = {}  # Key: sender, Value: list of DirectMessage obj
        self.friends = []
        self.sent_messages = {}

    def add_message(self, dm_object):
        """
        add the message user received from
        the others to the lise and save it
        to the profile
        """
        # self.load_profile()
        sender = dm_object.recipient
        if sender not in self.messages:
            self.messages[sender] = []
        self.messages[sender].append({'message': dm_object.message, 'timestamp': dm_object.timestamp})
        if sender not in self.friends:
            self.friends.append(sender)
        self.save_profile()

    def add_sent_message(self, dm_object):
        """
        add the message user send to others
        to the list and save it to the profile
        """
        self.load_profile()
        recipient = dm_object.recipient
        if recipient not in self.sent_messages:
            self.sent_messages[recipient] = []
        self.sent_messages[recipient].append({'message': dm_object.message, 'timestamp': dm_object.timestamp})
        if recipient not in self.friends:
            self.friends.append(recipient)
        self.save_profile()

    def add_friend(self, friend):
        if friend not in self.friends:
            self.friends.append(friend)
            self.save_profile()

    def load_messages(self, direct_messenger):
        """
        use the DirectMessenger instance to retrieve all messages
        """
        all_r_messages = direct_messenger.retrieve_all()
        all_s_messages = direct_messenger.sent_messages
        for rmsg in all_r_messages:
            self.add_message(rmsg)
        for smsg in all_s_messages:
            self.add_sent_message(smsg)
        self.save_profile()

    def add_post(self, post: Post) -> None:
        """
        accepts a Post object as parameter and appends it to the posts list.
        """
        self._posts.append(post)

    def del_post(self, index: int) -> bool:
        """
        removes a Post at a given index and returns
        True if successful and False if an invalid index was supplied.
        """
        try:
            del self._posts[index]
            return True
        except IndexError:
            return False

    def get_posts(self) -> list[Post]:
        """
        returns the list object containing all posts that
        have been added to the Profile object
        """
        return self._posts

    def save_profile(self) -> None:
        """
        save the user profile in dsu file named with username
        if dsu file does not exit, then create a new one
        """
        p = Path(f"{self.username}.dsu")

        if p.exists() and p.suffix == '.dsu':
            try:
                f = open(p, 'w')
                json.dump(self.__dict__, f)
                f.close()
            except Exception as ex:
                raise DsuFileError("Error while attempting to process the DSU file.", ex)
        elif not p.exists():
            with open(p, 'w') as f:
                json.dump(self.__dict__, f)
                f.close()
        else:
            raise DsuFileError("Invalid DSU file path or type")

    def load_profile(self) -> None:
        """
        load_profile will populate the current instance of Profile
        with data stored in a DSU file.
        """
        p = Path(f"{self.username}.dsu")

        if p.exists() and p.suffix == '.dsu':
            try:
                f = open(p, 'r')
                obj = json.load(f)
                self.username = obj['username']
                self.password = obj['password']
                self.dsuserver = obj['dsuserver']
                self.bio = obj['bio']
                for post_obj in obj['_posts']:
                    post = Post(post_obj['entry'], post_obj['timestamp'])
                    self._posts.append(post)
                self.messages = obj.get('messages', {})
                self.friends = obj.get('friends', [])
                self.sent_messages = obj.get('sent_messages', {})
                f.close()
            except Exception as ex:
                raise DsuProfileError(ex)
        else:
            raise DsuFileError()
