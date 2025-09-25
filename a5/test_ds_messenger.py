"""
testing the ds_messenger module functions
"""
import unittest
from ds_messenger import DirectMessenger, DirectMessage


class TestDSMessenger(unittest.TestCase):
    """
    this class include test for retrieve messages
    """
    def test_retrieve(self):
        """
        test if successfully connected to the server
        """
        server = "168.235.86.101"
        user = "bobetta"
        pwd = "bobetta"
        recipient = DirectMessenger(server, user, pwd, port=3021)
        result = print(recipient.retrieve_all())
        self.assertTrue({"response":
                         {"type": "ok",
                          "message": "Welcome back, bobetta",
                          "token": "40a33736-9a85-46bb-ac16-fcafedf140e6"}}, result)

    def test_retrieve_all(self):
        """
        this function test if retrieve_all returns a list
        which contains a list of DirectMessage objects
        """
        server = "168.235.86.101"
        recipient = DirectMessenger(server, "bobetta", "bobetta", port=3021)
        result = recipient.retrieve_all()
        self.assertIsInstance(result, list)
        self.assertNotEqual(len(result), 0)
        self.assertIsInstance(result[0], DirectMessage)

    def test_retrieve_new(self):
        """
        this function test if retrieve_new returns a list
        which contains a list of DirectMessage objects
        """
        server = "168.235.86.101"
        recipient = DirectMessenger(server, "bobetta", "bobetta", port=3021)
        result = recipient.retrieve_all()
        self.assertIsInstance(result, list)
        self.assertIsInstance(result[0], DirectMessage)

    def test_send(self):
        """
        this function tests if send function will return
        True when sending the messgae successfully, or
        return False when failed to send a message
        """
        server = "168.235.86.101"
        sender = DirectMessenger(server, "bobetta", "bobetta", port=3021)
        true_result = sender.send("hi", "Matcha")
        self.assertTrue(true_result)
        sender2 = DirectMessenger("wrong_ip", "bobetta", "bobetta", port=3021)
        false_result = sender2.send("hi", "Matcha")
        self.assertFalse(false_result)


if __name__ == '__main__':
    unittest.main()
