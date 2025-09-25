"""
this module contains the classess and functions
for the ics32 Messenger GUI
"""
# Katy Wu
# 70128981
# yeqiw1@uci.edu

import tkinter as tk
from tkinter import ttk, filedialog, simpledialog
import time
import datetime
from typing import Text
from ds_messenger import DirectMessenger, DirectMessage
from Profile import Profile


class Body(tk.Frame):
    """
    the body class of the messenger GUI
    """
    def __init__(self, root, recipient_selected_callback=None):
        tk.Frame.__init__(self, root)
        self.root = root
        self._contacts = [str]
        self._select_callback = recipient_selected_callback
        self._draw()

    def node_select(self, event):
        """
        select the user/contact from the side
        """
        index = int(self.posts_tree.selection()[0])
        entry = self._contacts[index]
        if self._select_callback is not None:
            self._select_callback(entry)

    def insert_contact(self, contact: str):
        """
        add the contact to the left side of GUI
        """
        self._contacts.append(contact)
        id = len(self._contacts) - 1
        self._insert_contact_tree(id, contact)

    def _insert_contact_tree(self, id, contact: str):
        """
        if too many contacts, add ... after the 24th
        """
        if len(contact) > 25:
            entry = contact[:24] + "..."
        id = self.posts_tree.insert('', id, id, text=contact)

    def reset_message_box(self):
        """
        clear the message box
        """
        self.entry_editor.delete(1.0, tk.END)

    def insert_user_message(self, message: str):
        """
        put the user sent msg on the right side
        """
        self.entry_editor.insert(1.0, message + '\n', 'entry-right')

    def insert_contact_message(self, message: str):
        """
        put the user received msg on the left side
        """
        self.entry_editor.insert(1.0, message + '\n', 'entry-left')

    def get_text_entry(self) -> str:
        """
        get the text user entered
        """
        return self.message_editor.get('1.0', 'end').rstrip()

    def reset_text_entry(self):
        """
        clear the text user entered
        """
        self.message_editor.delete(1.0, tk.END)

    def set_text_entry(self, text: str):
        self.message_editor.delete(1.0, tk.END)
        self.message_editor.insert(1.0, text)

    def _draw(self):
        posts_frame = tk.Frame(master=self, width=250)
        posts_frame.pack(fill=tk.BOTH, side=tk.LEFT)

        self.posts_tree = ttk.Treeview(posts_frame)
        self.posts_tree.bind("<<TreeviewSelect>>", self.node_select)
        self.posts_tree.pack(fill=tk.BOTH, side=tk.TOP,
                             expand=True, padx=5, pady=5)

        entry_frame = tk.Frame(master=self, bg="pink")
        entry_frame.pack(fill=tk.BOTH, side=tk.TOP, expand=True)

        editor_frame = tk.Frame(master=entry_frame, bg="green")
        editor_frame.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

        scroll_frame = tk.Frame(master=entry_frame, bg="blue", width=10)
        scroll_frame.pack(fill=tk.BOTH, side=tk.LEFT, expand=False)

        message_frame = tk.Frame(master=self, bg="yellow")
        message_frame.pack(fill=tk.BOTH, side=tk.TOP, expand=False)

        self.message_editor = tk.Text(message_frame, width=0, height=5, bg="moccasin")
        self.message_editor.pack(fill=tk.BOTH, side=tk.LEFT,
                                 expand=True, padx=0, pady=0)

        self.entry_editor = tk.Text(editor_frame, width=0, height=5, bg="lightyellow")
        self.entry_editor.tag_configure('entry-right', justify='right')
        self.entry_editor.tag_configure('entry-left', justify='left')
        self.entry_editor.pack(fill=tk.BOTH, side=tk.LEFT,
                               expand=True, padx=0, pady=0)

        entry_editor_scrollbar = tk.Scrollbar(master=scroll_frame,
                                              command=self.entry_editor.yview)
        self.entry_editor['yscrollcommand'] = entry_editor_scrollbar.set
        entry_editor_scrollbar.pack(fill=tk.Y, side=tk.LEFT,
                                    expand=False, padx=0, pady=0)


class Footer(tk.Frame):
    """
    the footer class, include the send
    """
    def __init__(self, root, send_callback=None):
        tk.Frame.__init__(self, root)
        self.root = root
        self._send_callback = send_callback
        self._draw()

    def send_click(self):
        """
        send button's click command
        """
        if self._send_callback is not None:
            self._send_callback()

    def _draw(self):
        send_button = tk.Button(master=self, text="Send", width=20, bg="lavenderblush", command=self.send_click)
        send_button.pack(fill=tk.BOTH, side=tk.RIGHT, padx=5, pady=5)
        self.footer_label = tk.Label(master=self, text="Ready.")
        self.footer_label.pack(fill=tk.BOTH, side=tk.LEFT, padx=5)


class NewContactDialog(tk.simpledialog.Dialog):
    """
    ask for user info and log in
    """
    def __init__(self, root, title=None, user=None, pwd=None, server=None):
        self.root = root
        self.server = server
        self.user = user
        self.pwd = pwd
        super().__init__(root, title)

    def body(self, frame):
        color = "lightgreen"
        custom_font = ("Fixedsys", 14)

        self.server_label = tk.Label(frame, width=30, text="DS Server Address", bg=color, font=custom_font)
        self.server_label.pack()
        server = tk.StringVar()
        server.set("168.235.86.101")
        self.server_entry = tk.Entry(frame, width=30, font=custom_font, textvariable=server)
        self.server_entry.insert(tk.END, self.server or "")
        self.server_entry.pack()

        self.username_label = tk.Label(frame, width=30, text="Username", bg=color, font=custom_font)
        self.username_label.pack()
        username = tk.StringVar()
        username.set("Matcha")
        self.username_entry = tk.Entry(frame, width=30, font=custom_font, textvariable=username)
        self.username_entry.insert(tk.END, self.user or "")
        self.username_entry.pack()

        self.password_label = tk.Label(frame, width=30, text="Password", bg=color, font=custom_font)
        self.password_label.pack()
        password = tk.StringVar()
        password.set("katywu1023")
        self.password_entry = tk.Entry(frame, width=30, font=custom_font, show='*', textvariable=password)
        self.password_entry.insert(tk.END, self.pwd or "")
        self.password_entry.pack()

    def apply(self):
        self.user = self.username_entry.get()
        self.pwd = self.password_entry.get()
        self.server = self.server_entry.get()


class MainApp(tk.Frame):
    """
    the main functions for this GUI
    """
    def __init__(self, root):
        tk.Frame.__init__(self, root)
        self.root = root
        self.username = None
        self.password = None
        self.server = None
        self.recipient = None
        self.sender = None
        self.direct_messenger = DirectMessenger(self.server, self.username, self.password)
        self.profile = None
        self.body = None
        self.footer = None
        self._draw()
        self.configure_server()
        self.body.insert_contact("studentexw23")  # adding one example student.

    def convert_time(timestamp):
        """
        convert timestamp to human readable
        """
        dt_object = datetime.datetime.fromtimestamp(timestamp)
        month_day = dt_object.strftime('%m-%d')
        return month_day

    def send_message(self):
        """
        send the message when user enters text
        and click the send button.
        """
        if self.recipient:
            message = self.body.get_text_entry()
            if self.direct_messenger.send(message, self.recipient):
                dm = DirectMessage()
                dm.recipient = self.recipient
                dm.message = message
                dm.timestamp = time.time()
                self.profile.add_sent_message(dm)
                print(dm)
                self.profile.save_profile()
                # Update the UI with the sent message
                # This might be adjusted depending on how you want to display messages
                self.body.reset_message_box()
                self.display_messages_in_gui()
                self.body.reset_text_entry()
            else:
                print("Failed to send message.")

    def add_contact(self):
        """
        add new contact to the left side of GUI
        """
        new_contact = simpledialog.askstring("Add Contact", "Enter the username of the contact:")
        if new_contact:
            self.body.insert_contact(new_contact)
            self.profile.add_friend(new_contact)
            self.profile.save_profile()
        pass

    def recipient_selected(self, recipient):
        """
        select the recipient and will display
        user's text history with the contact
        """
        self.recipient = recipient
        self.body.reset_message_box()
        self.display_messages_in_gui()

    def configure_server(self):
        """
        login to the server and the user
        """
        ud = NewContactDialog(self.root, "Configure Account(Enter your account info)",
                              self.username, self.password, self.server)
        self.username = ud.user
        self.password = ud.pwd
        self.server = ud.server
        self.direct_messenger = DirectMessenger(self.server, self.username, self.password)
        self.profile = Profile(self.server, self.username, self.password)
        self.profile.load_messages(self.direct_messenger)
        self.profile.load_profile()
        for sender in self.profile.friends:
            self.body.insert_contact(sender)

    def display_messages_in_gui(self):
        if self.profile:
            sender = self.recipient
            # sender = self.sender #edit
            # recipient = self.recipient #edit
            messages = self.profile.messages.get(sender, [])
            s_messages = self.profile.sent_messages.get(sender, [])
            combine = messages + s_messages
        # Sort the messages by 'timestamp'. Use reverse=True to sort in descending order,
        # which is useful if you want the newest messages first.
            for message in combine:
                message['timestamp'] = float(message['timestamp'])
            sorted_messages = sorted(combine, key=lambda x: x['timestamp'], reverse=True)
            for message in sorted_messages:
                formatted_message = f"{sender}: {message['message']}"
                if message in messages:
                    self.body.insert_contact_message(formatted_message)
                elif message in s_messages:
                    formatted_message = f"{self.username}: {message['message']}"
                    self.body.insert_user_message(formatted_message)

    def check_new(self):
        # You must implement this!
        new_message = self.direct_messenger.retrieve_new()
        if len(new_message) != 0:
            for i in new_message:
                self.profile.add_message(i)
            self.profile.save_profile()
            self.body.reset_message_box()
            self.display_messages_in_gui()
        self.root.after(2000, self.check_new)

    def _draw(self):
        # Build a menu and add it to the root frame.
        menu_bar = tk.Menu(self.root)
        self.root['menu'] = menu_bar
        menu_file = tk.Menu(menu_bar, bg="Pink")

        menu_bar.add_cascade(menu=menu_file, label='File')
        menu_file.add_command(label='New')
        menu_file.add_command(label='Open...')
        menu_file.add_command(label='Close')

        settings_file = tk.Menu(menu_bar, bg="Yellow")
        menu_bar.add_cascade(menu=settings_file, label='Settings')
        settings_file.add_command(label='Add Contact',
                                  command=self.add_contact)
        settings_file.add_command(label='Configure DS Server',
                                  command=self.configure_server)

        self.body = Body(self.root,
                         recipient_selected_callback=self.recipient_selected)
        self.body.pack(fill=tk.BOTH, side=tk.TOP, expand=True)
        self.footer = Footer(self.root, send_callback=self.send_message)
        self.footer.pack(fill=tk.BOTH, side=tk.BOTTOM)


if __name__ == "__main__":
    # All Tkinter programs start with a root window. We will name ours 'main'.
    main = tk.Tk()

    # 'title' assigns a text value to the Title Bar area of a window.
    main.title("MatChat")

    # This is just an arbitrary starting point. You can change the value
    # around to see how the starting size of the window changes.
    main.geometry("720x480")
    # adding this option removes some legacy behavior with menus that
    # some modern OSes don't support. If you're curious, feel free to comment
    # out and see how the menu changes.
    main.option_add('*tearOff', False)

    # Initialize the MainApp class, which is the starting point for the
    # widgets used in the program. All of the classes that we use,
    # subclass Tk.Frame, since our root frame is main, we initialize
    # the class with it.
    app = MainApp(main)

    # When update is called, we finalize the states of all widgets that
    # have been configured within the root frame. Here, update ensures that
    # we get an accurate width and height reading based on the types of widgets
    # we have used. minsize prevents the root window from resizing too small.
    # Feel free to comment it out and see how the resizing
    # behavior of the window changes.
    main.update()
    main.minsize(main.winfo_width(), main.winfo_height())
    id = main.after(2000, app.check_new)
    print(id)
    # And finally, start up the event loop for the program (you can find
    # more on this in lectures of week 9 and 10).
    main.mainloop()
