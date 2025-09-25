"""
testing the ds_protocol module functioons
"""
import unittest
import ds_protocol


class TestDSMessageProtocol(unittest.TestCase):
    """
    this class include test for join, post, bio, and extract_json
    """
    def test_join(self):
        """
        test if the username and password
        can be joined together successfully
        """
        username = "katy"
        password = "041023"
        expected = '{"join": {"username": "katy", "password": "041023", "token": ""}}'
        result = ds_protocol.join(username, password)
        self.assertEqual(result, expected)
        self.assertTrue(result.startswith('{"join":'))
        self.assertIn('token', result)
        self.assertIn('username', result)
        self.assertIn('password', result)

    def test_post(self):
        """
        test post function
        """
        token = "m1a2t3c4h5a6"
        message = "Hello, world!"
        result = ds_protocol.post(token, message)
        self.assertTrue('"token": "m1a2t3c4h5a6"' in result)
        self.assertTrue('"entry": "Hello, world!"' in result)
        self.assertTrue('"timestamp":' in result)
        self.assertTrue(result.startswith('{"token":'))
        self.assertIn('post', result)

    def test_bio(self):
        """
        test bio function
        """
        token = "test_token"
        bio = "Test bio content"
        bio_msg = ds_protocol.bio(token, bio)
        self.assertTrue(bio_msg.startswith('{"token":'))
        self.assertIn('token', bio_msg)
        self.assertIn('bio', bio_msg)

    def test_extract_json(self):
        """
        test extract_json function
        """
        json_msg = '{"response": {"type": "ok", "message": "Matcha", "token": "test_token"}}'
        response = ds_protocol.extract_json(json_msg)
        self.assertEqual(response.type, "ok")
        self.assertEqual(response.msg, "Matcha")
        self.assertEqual(response.token, "test_token")

    def test_extract_json_valid_single_message(self):
        """
        this function should return namedtuple containing type, msg, and token
        """
        json_msg = '{"response": {"type": "ok", "message": "Success", "token": "m1a2t3c4h5a6"}}'
        expected = ds_protocol.ServerResponse(type='ok', msg='Success', token='m1a2t3c4h5a6')
        result = ds_protocol.extract_json(json_msg)
        self.assertEqual(result, expected)


if __name__ == '__main__':
    unittest.main()
