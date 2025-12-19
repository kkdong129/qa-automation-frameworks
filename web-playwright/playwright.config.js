const { devices } = require('@playwright/test');

module.exports = {
    globalSetup: require.resolve('./set-up/global-setup.js'),
    use: {
      baseURL: 'https://playground-stage.kemi.io',
      headless: true,
      //viewport: { width: 1280, height: 720 },
      ignoreHTTPSErrors: true,
    },
    projects: [
      {
        name: 'chromium',
        use: { ...devices['Desktop Chrome'] },
      },
      {
        name: 'firefox',
        use: { ...devices['Desktop Firefox'] },
      },
      {
        name: 'webkit',
        use: { ...devices['Desktop Safari'] },
      },
    ]
  };
