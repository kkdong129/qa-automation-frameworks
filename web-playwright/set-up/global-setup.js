const config = require('../playwright.config');
const { chromium } = require('@playwright/test');
//npm i -D dotenv
require('dotenv').config();

module.exports = async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();

  await page.goto(config.use.baseURL);
  await page.locator('//*[@id="kemi-root"]/div[1]/div[1]/div/div/button[1]').click();

  //kakao
  // await page.locator('//*[@id="kemi-modal-root"]/div/div/div[2]/div/button[1]').click();
  // await page.fill('//*[@id="id_email_2"]', process.env.LOGIN_USERID);
  // await page.fill('//*[@id="id_password_3"]', process.env.LOGIN_PASSWORD);
  // await page.click('//*[@id="login-form"]/fieldset/div[8]/button[1]');
  // await page.waitForTimeout(5000);

  //naver
  await page.locator('//*[@id="kemi-modal-root"]/div/div/div[2]/div/button[2]').click();
  await page.fill('//*[@id="id"]', process.env.LOGIN_USERID);
  await page.fill('//*[@id="pw"]', process.env.LOGIN_PASSWORD);
  await page.locator('//*[@id="log.login"]').click();
  await page.waitForTimeout(5000);

  await page.context().storageState({ path: 'set-up/auth.json' });
  await browser.close();
};