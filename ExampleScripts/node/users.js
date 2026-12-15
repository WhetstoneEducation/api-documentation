#!/usr/bin/env node

// Grow API reference: https://grow-docs.leveldata.com/#api-Users

// Import all of the helper functions that we need.
const { http, getAuthHeader, authenticate, parseUpdateFields } = require('./utils');

/**
 * This function will return all users from your allowed districts in a paginated format.
 * @param accessToken The accessToken will authorize you to communicate with our API.
 */
const getAllUsers = async (accessToken) => {
  const endpoint = '/external/users';
  const res = await http.get(endpoint, getAuthHeader(accessToken));
  if (res && res.body) {
    return res.body;
  } else {
    return null;
  }
}

/**
 * This function will return a specific user by ID that you have access to.
 * @param accessToken The accessToken will authorize you to communicate with our API.
 * @param userId The ID of the user you want to GET.
 */
const getUserById = async (accessToken, userId) => {
  const endpoint = `/external/users/${encodeURIComponent(userId)}`;
  const res = await http.get(endpoint, getAuthHeader(accessToken));
  if (res && res.body) {
    return res.body;
  } else {
    return null;
  }
}

/**
 * This function will update a specific user by ID that you have access to.
 * @param accessToken The accessToken will authorize you to communicate with our API.
 * @param userId The ID of the user you want to update.
 * @param fieldsToUpdate A JSON object representing the fields you want to update on the user.
 */
const updateUserById = async (accessToken, userId, fieldsToUpdate) => {
  const endpoint = `/external/users/${encodeURIComponent(userId)}`;
  const res = await http.put(endpoint, fieldsToUpdate, getAuthHeader(accessToken));
  if (res && res.body) {
    return res.body;
  } else {
    return null;
  }
}

async function main() {
  const [userId, updateJson] = process.argv.slice(2);
  const fieldsToUpdate = parseUpdateFields(userId, updateJson);
  const authToken = await authenticate();

  let result;
  if (fieldsToUpdate !== undefined) {
    result = await updateUserById(authToken, userId, fieldsToUpdate);
  } else if (userId) {
    result = await getUserById(authToken, userId);
  } else {
    result = await getAllUsers(authToken);
  }
  console.log(JSON.stringify(result, null, 2));
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
