#!/usr/bin/env node

// Grow API reference: https://grow-docs.leveldata.com/#api-Schools

// Import all of the helper functions that we need.
const { http, getAuthHeader, authenticate, parseUpdateFields } = require('./utils');

/**
 * This function will return all schools from your allowed districts in a paginated format.
 * @param accessToken The accessToken will authorize you to communicate with our API.
 */
const getAllSchools = async (accessToken) => {
  const endpoint = `/external/schools`;
  const res = await http.get(endpoint, getAuthHeader(accessToken));
  if (res && res.body) {
    return res.body;
  } else {
    return null;
  }
}

/**
 * This function will return a specific school by ID that you have access to.
 * @param accessToken The accessToken will authorize you to communicate with our API.
 * @param schoolId The ID of the school you want to GET.
 */
const getSchoolById = async (accessToken, schoolId) => {
  const endpoint = `/external/schools/${encodeURIComponent(schoolId)}`;
  const res = await http.get(endpoint, getAuthHeader(accessToken));
  if (res && res.body) {
    return res.body;
  } else {
    return null;
  }
}

/**
 * Update a School's fields by its ID.
 * There are some specific rules here. Please view the docs for up to date information:
 * https://grow-docs.leveldata.com/#api-Schools-UpdateSchool
 * @param accessToken The accessToken will authorize you to communicate with our API.
 * @param schoolId The ID of the school you want to update.
 * @param fieldsToUpdate A JSON object representing the fields you want to update on the school.
 */
const updateSchoolById = async (accessToken, schoolId, fieldsToUpdate) => {
  const endpoint = `/external/schools/${encodeURIComponent(schoolId)}`;
  const res = await http.put(endpoint, fieldsToUpdate, getAuthHeader(accessToken));
  if (res && res.body) {
    return res.body;
  } else {
    return null;
  }
}

async function main() {
  const [schoolId, updateJson] = process.argv.slice(2);
  const fieldsToUpdate = parseUpdateFields(schoolId, updateJson);
  const authToken = await authenticate();

  let result;
  if (fieldsToUpdate !== undefined) {
    result = await updateSchoolById(authToken, schoolId, fieldsToUpdate);
  } else if (schoolId) {
    result = await getSchoolById(authToken, schoolId);
  } else {
    result = await getAllSchools(authToken);
  }
  console.log(JSON.stringify(result, null, 2));
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
