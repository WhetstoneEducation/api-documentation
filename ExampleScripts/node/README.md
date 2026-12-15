# Grow API examples for Node.js

Install a [supported Node.js LTS release](https://nodejs.org/). The scripts use Node.js built-in modules and need no extra packages.

Open a terminal in `ExampleScripts/node`. Set `GROW_CLIENT_ID` and `GROW_CLIENT_SECRET` in your environment. Use the credentials from Client Auth Management in Grow. See [Authorization](https://grow-docs.leveldata.com/#api-Authentication) for details.

The scripts use `https://grow-api.leveldata.com` and request a token with `POST /auth/client/token`.

## List users or schools

Run either command to print the first page of records:

```sh
node users.js
node schools.js
```

## Get or update one record

Pass a record ID to get that record. Replace `USER_ID` and `SCHOOL_ID` with IDs from Grow.

```sh
node users.js USER_ID
node schools.js SCHOOL_ID
```

Pass a JSON object as the second argument to send an update. These commands change data in Grow. Replace `DISTRICT_ID` with the district ID for the school.

```sh
node users.js USER_ID '{"first":"Taylor"}'
node schools.js SCHOOL_ID '{"district":"DISTRICT_ID","name":"Training School"}'
```

See the [user update](https://grow-docs.leveldata.com/#api-Users-UpdateUser) and [school update](https://grow-docs.leveldata.com/#api-Schools-UpdateSchool) docs for accepted fields. If you send `observationGroups` in a school update, include all groups you want to keep. Grow replaces the full list.
