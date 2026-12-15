/**
 * This configuration object will help you define the constants and secrets that you can use in your other scripts.
 */
const configuration = {
  BASE_URL: 'https://grow-api.leveldata.com',

  // Get these credentials from Client Auth Management in Grow.
  CLIENT_ID: process.env.GROW_CLIENT_ID,
  CLIENT_SECRET: process.env.GROW_CLIENT_SECRET
}

module.exports = configuration;
