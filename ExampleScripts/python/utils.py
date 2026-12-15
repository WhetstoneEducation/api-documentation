import requests
import base64
from config import CLIENT_ID, CLIENT_SECRET, BASE_URL

'''
Get an access token from the Grow API with the client credentials.
'''
def authenticate():
    client_id = CLIENT_ID
    client_secret = CLIENT_SECRET

    if not client_id or not client_secret:
        raise ValueError('Set GROW_CLIENT_ID and GROW_CLIENT_SECRET before running the example.')

    encoded_credentials = encodeCredentials(client_id, client_secret)
    response = requests.post(
        BASE_URL.rstrip('/') + '/auth/client/token',
        headers={
            'Authorization': encoded_credentials,
            'Content-Type': 'application/x-www-form-urlencoded',
        },
    )
    response.raise_for_status()
    return response.json()['access_token']


'''
Encode the client ID and secret, separated by a colon, for HTTP Basic authentication.
'''
def encodeCredentials(client_id, client_secret):
    client_credential_string = client_id + ':' + client_secret
    encoded_credentials = base64.b64encode(client_credential_string.encode("utf-8"))
    encoded_credentials_string = str(encoded_credentials, "utf-8")
    return 'Basic ' + encoded_credentials_string
