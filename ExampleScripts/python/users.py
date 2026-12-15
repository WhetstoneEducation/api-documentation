#!/usr/bin/env python3

import argparse
import pprint
from urllib.parse import quote

import requests

from config import BASE_URL
from utils import authenticate, parse_update_fields

# Grow API reference: https://grow-docs.leveldata.com/#api-Users

'''
This function will return all users from your allowed districts in a paginated format.
'''
def getAllUsers(access_token):
    response = requests.get(
        BASE_URL.rstrip('/') + '/external/users',
        headers={'Authorization': 'Bearer ' + access_token}
    )
    response.raise_for_status()
    return response.json()['data']

'''
This function will return a specific user by ID that you have access to.
'''
def getUserById(access_token, get_user_id):
    response = requests.get(
        BASE_URL.rstrip('/') + '/external/users/' + quote(get_user_id, safe=''),
        headers={'Authorization': 'Bearer ' + access_token}
    )
    response.raise_for_status()
    return response.json()

'''
This function will update a specific user by ID that you have access to.
'''
def updateUserById(access_token, update_user_id, fields_to_update):
    response = requests.put(
        BASE_URL.rstrip('/') + '/external/users/' + quote(update_user_id, safe=''),
        headers={'Authorization': 'Bearer ' + access_token},
        json=fields_to_update
    )
    response.raise_for_status()
    return response.json()


def main():
    parser = argparse.ArgumentParser(description='List, get, or update Grow users.')
    parser.add_argument('user_id', nargs='?', help='ID of the user to get or update')
    parser.add_argument('update_json', nargs='?', type=parse_update_fields, help='JSON fields to update')
    args = parser.parse_args()
    if args.update_json is not None and not args.user_id.strip():
        parser.error('Provide a nonempty record ID for an update.')
    token = authenticate()

    if args.update_json is not None:
        result = updateUserById(token, args.user_id, args.update_json)
    elif args.user_id:
        result = getUserById(token, args.user_id)
    else:
        result = getAllUsers(token)
    pprint.pprint(result)


if __name__ == '__main__':
    main()

