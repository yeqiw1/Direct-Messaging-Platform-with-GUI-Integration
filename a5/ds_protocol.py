"""
ds_protocol module, added new features in the previous protocol module
"""
# Katy Wu
# yeqiw1@uci.edu
# 70128981

import json
from collections import namedtuple
import time
from Profile import Post


ServerResponse = namedtuple('ServerResponse', ['type', 'msg', 'token'])


def extract_json(json_msg: str) -> ServerResponse:
    '''
    Call the json.loads function on a json string
    and convert it to a DataTuple object
    '''
    try:
        json_obj = json.loads(json_msg)
        response = json_obj['response']
        type = response['type']
        if 'message' in response:
            msg = response['message']
            token = response['token']
            return ServerResponse(type, msg, token)
        elif 'messages' in response:
            messages = response['messages']
            formatted_messages = []
            for message in messages:
                formatted_messages.append({
                    'message': message['message'],
                    'from': message['from'],
                    'timestamp': message['timestamp']
                })
            return ServerResponse(type, formatted_messages)
        else:
            print("Invalid JSON format: 'message' or 'messages' not found.")
    except json.JSONDecodeError:
        print("Json cannot be decoded.")


def join(username, password):
    '''
    join the username and password together
    '''
    join_msg = json.dumps({
        "join": {
            "username": username,
            "password": password,
            "token": ""
        }
    })
    return join_msg


def post(token, message):
    '''
    post with message and timstamp
    '''
    new_post = Post(entry=message)
    post_msg = json.dumps({
        "token": token,
        "post": {
            "entry": message,
            "timestamp": new_post.timestamp
        }
    })
    return post_msg


def bio(token, bio):
    '''
    publish bio with timestamp
    '''
    new_bio = Post(entry=bio)
    bio_msg = json.dumps({
        "token": token,
        "bio": {
            "entry": bio,
            "timestamp": new_bio.timestamp
        }
    })
    return bio_msg


def direct_message(token, message, recipient):
    """
    send a directmessage to another DS user
    """
    direct_msg = json.dumps({
        "token": token,
        "directmessage": {
            "entry": message,
            "recipient": recipient,
            "timestamp": time.time()
            }
    })
    return direct_msg


def unread_message(token):
    """
    request unread messages from the DS server
    """
    unread_msg = json.dumps({
        "token": token,
        "directmessage": "new"
    })
    return unread_msg


def all_message(token):
    """
    request all messages from the DS server
    """
    all_msg = json.dumps({
        "token": token,
        "directmessage": "all"
    })
    return all_msg
