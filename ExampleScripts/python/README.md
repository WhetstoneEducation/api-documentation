# Grow API examples for Python

Install a [supported Python 3 release](https://www.python.org/downloads/). Open a terminal in `ExampleScripts/python` and install `requests` in a virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Set `GROW_CLIENT_ID` and `GROW_CLIENT_SECRET` in your environment. Use the credentials from Client Auth Management in Grow. See [Authorization](https://grow-docs.leveldata.com/#api-Authentication) for details.

The scripts use `https://grow-api.leveldata.com` and request a token with `POST /auth/client/token`.

## List users or schools

Run either command to print the first page of records:

```sh
python users.py
python schools.py
```

## Get or update one record

Pass a record ID to get that record. Replace `USER_ID` and `SCHOOL_ID` with IDs from Grow.

```sh
python users.py USER_ID
python schools.py SCHOOL_ID
```

Pass a JSON object as the second argument to send an update. These commands change data in Grow. Replace `DISTRICT_ID` with the district ID for the school.

```sh
python users.py USER_ID '{"first":"Taylor"}'
python schools.py SCHOOL_ID '{"district":"DISTRICT_ID","name":"Training School"}'
```

See the [user update](https://grow-docs.leveldata.com/#api-Users-UpdateUser) and [school update](https://grow-docs.leveldata.com/#api-Schools-UpdateSchool) docs for accepted fields. If you send `observationGroups` in a school update, include all groups you want to keep. Grow replaces the full list.
