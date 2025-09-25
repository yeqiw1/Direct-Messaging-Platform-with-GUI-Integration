# Katy Wu
# yeqiw1@uci.edu
# 70128981
"""
this module contains two classes and methods of sending and retrieving
messages from the server.
"""
import socket
import json
import time
from pathlib import Path
import ds_protocol


class DirectMessage:
    """
    messages will be stored as this class object
    with attributes of recipient, message, and timestamp
    """
    def __init__(self):
        self.recipient = None
        self.message = None
        self.timestamp = None


class DirectMessenger:
    """
    contains three method, send, retrieve_new, and retrieve_all
    """
    def __init__(self, dsuserver=None, username=None, password=None, port=3021):
        self.token = None
        self.dsuserver = dsuserver
        self.username = username
        self.password = password
        self.port = port
        self.sent_messages = []

    def send(self, message: str, recipient: str) -> bool:
        """
        return true if message successfully sent, false if send failed.
        """
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
                client.connect((self.dsuserver, self.port))

                print(f"client connected to {self.dsuserver} on {self.port}")

                join_msg = ds_protocol.join(self.username, self.password)

                send = client.makefile('w')
                recv = client.makefile('r')

                send.write(join_msg + '\r\n')
                send.flush()

                resp = recv.readline()
                print(resp)

                token = json.loads(resp)["response"]["token"]

                direct_msg = ds_protocol.direct_message(token, message, recipient)
                send.write(direct_msg + '\r\n')
                send.flush()

                resp = recv.readline()
                print(resp)

                timestamp = time.time()
                sent_message = DirectMessage()
                sent_message.message = message
                sent_message.recipient = recipient
                sent_message.timestamp = timestamp
                self.sent_messages.append(sent_message)
                return True
        except Exception as e:
            print(f'Error: {e}')
            return False

    def retrieve_new(self) -> list:
        """
        return a list of DirectMessage objects containing all new messages
        """
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((self.dsuserver, self.port))
            join_msg = ds_protocol.join(self.username, self.password)

            send = client.makefile('w')
            recv = client.makefile('r')

            send.write(join_msg + '\r\n')
            send.flush()

            resp = recv.readline()
            print(resp)
            token = json.loads(resp)["response"]["token"]
            new_message = ds_protocol.unread_message(token)
            send.write(new_message + '\r\n')
            send.flush()

            new_messages = recv.readline().strip()

            new_messages_list = json.loads(new_messages)["response"]["messages"]
            all_dm = []
            for msg in new_messages_list:

                dm_object = DirectMessage()
                dm_object.message = msg["message"]
                dm_object.recipient = msg["from"]
                dm_object.timestamp = msg["timestamp"]
                all_dm.append(dm_object)

            return all_dm

    def retrieve_all(self) -> list:
        """
        return a list of DirectMessage objects containing all messages
        """
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((self.dsuserver, self.port))
            join_msg = ds_protocol.join(self.username, self.password)

            send = client.makefile('w')
            recv = client.makefile('r')

            send.write(join_msg + '\r\n')
            send.flush()

            resp = recv.readline()
            print(resp)
            token = json.loads(resp)["response"]["token"]
            all_msg = ds_protocol.all_message(token)
            send.write(all_msg + '\r\n')
            send.flush()

            all_messages = recv.readline().strip()
            all_messages_list = json.loads(all_messages)["response"]["messages"]
            all_dm = []
            for msg in all_messages_list:
                dm_object = DirectMessage()
                dm_object.message = msg["message"]
                dm_object.recipient = msg["from"]
                dm_object.timestamp = msg["timestamp"]
                all_dm.append(dm_object)
            return all_dm

# if __name__ == "__main__":
#     user_token = "e38a5a3c-71b9-41ca-9530-f069e9a12088"
#     message_content = "FCSFCS"
#     rec = "Matcha"
#     name = "bobetta"
#     server = "168.235.86.101"
#     messenger= DirectMessenger(server, name, name, port=3021)
#     messenger.token = "e38a5a3c-71b9-41ca-9530-f069e9a12088"
#     messenger.dsuserver = "168.235.86.101"
#     messenger.port = 3021
#     messenger.send(message_content, recipient)

#     recipient = DirectMessenger(server, rec, "katywu1023", port=3021)
#     print(recipient.retrieve_new())
#     print(recipient.retrieve_all())
