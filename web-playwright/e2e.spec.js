const { test, expect } = require('@playwright/test');
test.use({ storageState: 'set-up/auth.json' });
let testString = randomString(5);
let bufferTime = 3000;

test.describe('E2E kemi', () => {
  test.describe('login', () => {
    test('mykemi', async ({ page }) => {
      //given
      await page.goto('/', { waitUntil: 'load' });
      //when
      //then
      await expect(page).toHaveURL('/mykemi');
    });
  });

  test.describe('profile', () => {
    test('save name, link, bio', async ({ page }) => {
      //given
      await page.goto('/mykemi/edit-profile', { waitUntil: 'load' });
      await page.fill('input >> nth=0', testString);
      await page.fill('input >> nth=1', testString);
      await page.fill('textarea', testString);
      //when
      await page.click('button >> nth=0');
      page.waitForTimeout(bufferTime);
      //then
      await expect(page).toHaveURL('/mykemi');
      const profileName = page.locator('p >> nth=0');
      await expect(profileName).toHaveText(testString);
      const profileLink = page.locator('p >> nth=1');
      await expect(profileLink).toHaveText('kemi.io/'+testString.toLowerCase());
      const profileBio = page.locator('p >> nth=2');
      await expect(profileBio).toHaveText(testString);
    });

    test('add sns', async ({ page }) => {
      //given
      await page.goto('/mykemi/social', { waitUntil: 'load' });
      await page.fill('input >> nth=0', testString+'@wired.company');
      await page.fill('input >> nth=1', testString);
      await page.fill('input >> nth=2', 'www.youtube.com/c/'+testString);
      await page.fill('input >> nth=3', 'blog.naver.com/'+testString);
      await page.fill('input >> nth=4', 'www.facebook.com/'+testString);
      await page.fill('input >> nth=5', testString);
      await page.fill('input >> nth=6', testString);
      //when
      await page.click('span >> nth=1');
      page.waitForTimeout(bufferTime);
      //then
      await expect(page).toHaveURL('/mykemi');
      for (let i = 1; i < 8; i++) {
        let snsIcons = page.locator('a >> nth='+`${i}`);
        await expect(snsIcons).toBeVisible();
      };
    });

    test('delete sns', async ({ page }) => {
      //given
      await page.goto('/mykemi/social', { waitUntil: 'load' });
      for (let i = 0; i < 7; i++) {
        await page.fill('input >> nth='+`${i}`,'');  
      };
      //when
      await page.click('span >> nth=1');
      page.waitForTimeout(bufferTime);
      //then
      await expect(page).toHaveURL('/mykemi');
      for (let i = 3; i < 8; i++) {
        let snsIcons = page.locator('a >> nth='+`${i}`);
        await expect(snsIcons).not.toBeVisible();
      };
    });

    test.describe('card', () => {
      test('add link card', async ({ page }) => {
        //given
        await page.goto('/mykemi/card-type', { waitUntil: 'load' });
        //when
        //then
        await expect(page).toHaveURL('/mykemi');
      });
    });
  });
});

function randomString (num, prefix = "", suffix = "") {
  const chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXTZabcdefghiklmnopqrstuvwxyz";
  const stringLength = num;
  let randomstring = prefix+""+suffix;
  for (let i = 0; i < stringLength; i++) {
    const rnum = Math.floor(Math.random() * chars.length);
    randomstring += chars.substring(rnum, rnum + 1);
  };
  return randomstring;
};