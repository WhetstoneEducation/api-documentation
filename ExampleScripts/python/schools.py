#!/usr/bin/env python3

import argparse
import pprint
from urllib.parse import quote

import requests

from config import BASE_URL
from utils import authenticate, parse_update_fields

# Grow API reference: https://grow-docs.leveldata.com/#api-Schools

'''
This function will return all schools from your allowed districts in a paginated format.
'''
def getAllSchools(access_token):
    response = requests.get(
        BASE_URL.rstrip('/') + '/external/schools',
        headers={'Authorization': 'Bearer ' + access_token}
    )
    response.raise_for_status()
    return response.json()['data']

'''
This function will return a specific school by its ID.
'''
def getSchoolById(access_token, school_id):
    response = requests.get(
        BASE_URL.rstrip('/') + '/external/schools/' + quote(school_id, safe=''),
        headers={'Authorization': 'Bearer ' + access_token}
    )
    response.raise_for_status()
    return response.json()

'''
Update a School's fields by its ID.

There are some specific rules here. Please view the docs for up to date information:
https://grow-docs.leveldata.com/#api-Schools-UpdateSchool
'''
def updateSchoolById(access_token, school_id, fields_to_update):
    response = requests.put(
        BASE_URL.rstrip('/') + '/external/schools/' + quote(school_id, safe=''),
        headers={'Authorization': 'Bearer ' + access_token},
        json=fields_to_update
    )
    response.raise_for_status()
    return response.json()


def main():
    parser = argparse.ArgumentParser(description='List, get, or update Grow schools.')
    parser.add_argument('school_id', nargs='?', help='ID of the school to get or update')
    parser.add_argument('update_json', nargs='?', type=parse_update_fields, help='JSON fields to update')
    args = parser.parse_args()
    if args.update_json is not None and not args.school_id.strip():
        parser.error('Provide a nonempty record ID for an update.')
    token = authenticate()

    if args.update_json is not None:
        result = updateSchoolById(token, args.school_id, args.update_json)
    elif args.school_id:
        result = getSchoolById(token, args.school_id)
    else:
        result = getAllSchools(token)
    pprint.pprint(result)


if __name__ == '__main__':
    main()

