/// <reference types="cypress" />
//Cypress.env()에 들어가는 값은 cypress.env.jason 파일에 세팅을 해주어야합니다.
const kemi_token = Cypress.env("kemiToken");
const login_type = Cypress.env("loginType");
const sns_token = Cypress.env("snsToken");
const product_id = Cypress.env("productId");
const kemi_id = Cypress.env("kemiId");

let test_string = randomString(5);
let product_detail_page = kemi_id+"/products/"+product_id;
let checkout_page = "orders/"+product_id+"/checkout";
let kemi_link_page = kemi_id;
let view_preset = [
  "ipad-2", "ipad-mini", "iphone-7", "iphone-8", "iphone-x", "iphone-xr", "iphone-se2",
  "macbook-11", "macbook-13", "macbook-15", "macbook-16",
  "samsung-note9", "samsung-s10"
];

describe("Testing E2E", () => {
  /*
  beforeEach 테스트 실행시 매번 반복 동작함 (각각의 테스트를 실행하기 이전에 동작합니다)
  해상도 설정 > 엑세스 토큰 세팅 > 케미플레이그라운드(base url)로 이동
  */
  beforeEach(() => {
    let pick = Math.floor(Math.random() * view_preset.length);
    cy.viewport(view_preset[pick]);
    cy.setCookie("kemi-access-token", kemi_token);
    cy.setCookie("kemi-login-type", login_type);
    cy.setCookie(login_type.toLowerCase()+"-access-token", sns_token);
    cy.visit("/");
  });

  describe("Onboading", () => {
    it("Onboarding", () => {
    //given
    cy.visit("/debug-mode");
    cy.get("*[class^='Button_alert__']").eq(2).click();
    cy.visit("/mykemi");
    cy.get("*[class^='Input_input__']").clear().type(test_string);
    cy.get("*[class^='Button_default__']").click();
    cy.wait(3000);
    cy.contains('나중에 할래요').click();
    cy.wait(3000);
    cy.get("*[class^='Input_input__']").clear().type("https://linktr.ee/wired.et01");
    cy.wait(6000);
    cy.get("*[class^='Button_default__']").click();
    cy.wait(8000);
    cy.contains('나중에 할래요').click();
    cy.wait(6000);
  });

});

  describe("profile", () => {
    it("save name, link, bio", () => {
      //given
      let test_link_string = test_string.toLowerCase();
      cy.visit("/mykemi/edit-profile");
      cy.get("*[class^='Input_input__']").eq(0).clear().type(test_string);
      cy.get("*[class^='Input_input__']").eq(1).clear().type(test_link_string);
      cy.get("*[class^='Textarea_textarea__']").clear().type(test_string);
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.get("*[class^='Profile_profile__'").should("be.visible");
      cy.get("*[class^='Text_common__']").eq(1).invoke("text").should("eq", test_string);
      cy.get("*[class^='Text_common__']").eq(2).invoke("text").should("eq", "kemi.io/"+test_link_string);
      cy.get("*[class^='Text_common__']").eq(4).invoke("text").should("eq", test_string);
    });

    it("add sns", () => {
      //given
      cy.visit("/mykemi/social");
      cy.get("*[class^='Input_input__']").eq(0).clear().type(test_string+"@wired.company");
      cy.get("*[class^='Input_input__']").eq(1).clear().type(test_string);
      cy.get("*[class^='Input_input__']").eq(2).clear().type("www.youtube.com/c/"+test_string);
      cy.get("*[class^='Input_input__']").eq(3).clear().type("blog.naver.com/"+test_string);
      cy.get("*[class^='Input_input__']").eq(4).clear().type("www.facebook.com/"+test_string);
      cy.get("*[class^='Input_input__']").eq(5).clear().type(test_string);
      cy.get("*[class^='Input_input__']").eq(6).clear().type(test_string);
      //when
      cy.get("*[class^='Text_common__']").eq(1).click();
      //then
      cy.wait(3000);
      cy.get("a[href*="+test_string).should("be.visible").and("have.attr", "href");
    });

    it("delete sns", () => {
      //given
      cy.visit("/mykemi/social");
      for (let i = 0; i < 7; i++) {
        cy.get("*[class^='Input_input__']").eq(i).clear();
      };
      //when
      cy.get("*[class^='Text_common__']").eq(1).click();
      //then
      cy.wait(3000);
      cy.contains("a[href*="+test_string).should("not.exist");
    });
  });

  describe("Side menu", () => {
    it("Side menu", () => {
      //given
      test_string = randomString(5);
      cy.visit("/mykemi");
      cy.get("*[class^='SideMenuIcon_']").click();
      cy.visit("mykemi/personal-info");
      cy.get("*[class^='Input_input__']").eq(1).type(test_string);
      cy.get("*[class^='Input_input__']").eq(2).clear().type("0123345566");
      cy.get("*[class^='Input_input__']").eq(3).clear().type(test_string+"@wired.company");
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      //cy.wait(3000);
     // cy.contains(test_string).should("be.visible");
    });

    it("kemi analytics", () => {
      cy.visit("/mykemi");
      cy.get("*[class^='SideMenuIcon_']").click();
      cy.visit("mykemi/analytics/kemi/summary");
      cy.wait(3000);
      cy.get("*[class^='Tabs_item__']").eq(1).click();
      cy.wait(5000);
    });

    it("sales analytics", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='SideMenuIcon_']").click();
      cy.visit("mykemi/analytics/sales/summary");
      cy.wait(3000);
      cy.get("*[class^='Tabs_item__']").eq(1).click();
      cy.wait(5000);
      cy.get("*[class^='Tabs_item__']").eq(2).click();
      cy.wait(5000);
    });

  });

describe("New card", () => {
    it("add music card", () => {
      //given
      //test_string = randomString(5);
      cy.visit("/mykemi/music-card/add");
      cy.get("*[class^='Input_input__']").eq(0).type("https://open.spotify.com/playlist/37i9dQZF1DX9jVKQ9Qb4yD?si=3fdbe7fd2d6f4c7a");
      //cy.get("*[class^='Input_input__']").eq(1).type(test_string);
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      //cy.contains(test_string).should("be.visible");
    });

    it("edit music card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalDefault__']").click();
      cy.wait(3000);
      cy.get("*[class^='Input_input__']").eq(1).clear().type("edit music card");
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit music card").should("be.visible");
    });

    it("delete music card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //when
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit music card").should("not.exist");
    });

    it("add video card", () => {
      //given
      //test_string = randomString(5);
      cy.visit("/mykemi/video-card/add");
      cy.get("*[class^='Input_input__']").eq(0).type("https://youtu.be/qMwzWk81tVM");
      //cy.get("*[class^='Input_input__']").eq(1).type(test_string);
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      //cy.contains(test_string).should("be.visible");
    });


    it("edit video card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalDefault__']").click();
      cy.wait(3000);
      cy.get("*[class^='Input_input__']").eq(0).clear().type("https://vimeo.com/254069548");
      cy.wait(3000);
      cy.get("*[class^='Input_input__']").eq(1).clear().type("edit video card");
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit video card").should("be.visible");
    });

    it("delete video card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //when
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit video card").should("not.exist");
    });

  });

describe("card", () => {
    it("add link card", () => {
      //given
      test_string = randomString(5);
      cy.visit("/mykemi/links/add");
      cy.get("*[class^='Input_input__']").eq(0).type(test_string);
      cy.get("*[class^='Input_input__']").eq(1).type(test_string);
      cy.get("*[class^='Input_input__']").eq(2).type(test_string);
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains(test_string).should("be.visible");
    });

    it("edit link card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalDefault__']").click();
      cy.get("*[class^='Input_input__']").eq(1).clear().type("edit link card");
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit link card").should("be.visible");
    });

    it("delete link card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //when
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit link card").should("not.exist");
    });

    it("add text card", () => {
      //given
      test_string = randomString(5);
      cy.visit("/mykemi/text-card/add");
      cy.get("*[class^='Textarea_textarea__']").type(test_string);
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains(test_string).should("be.visible");
    });

    it("edit text card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalDefault__']").click();
      cy.get("*[class^='Textarea_textarea__']").clear().type("edit text card");
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit text card").should("be.visible");
    });

    it("delete text card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //when
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit text card").should("not.exist");
    });


    it("add product card", () => {
      //given
      test_string = randomString(5);
      cy.visit("/mykemi/products/"+product_id);
      cy.get("*[class^='Button_default__']").click();
      cy.get("*[class^='Input_input__']").first().type(test_string);
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains(test_string).should("be.visible");
    });

    it("edit product card", () => {
      //given
      //판매자 등록 필요
      cy.visit("/mykemi")
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalDefault__']").click();
      cy.get("*[class^='Input_input__']").eq(0).clear().type("edit product card");
      //when
      cy.get("*[class^='Button_submitTop__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit product card").should("be.visible");
    });

    it("delete product card", () => {
      //given
      cy.visit("/mykemi");
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //when
      cy.get("*[class^='Button_menuModalAlert__']").click();
      //then
      cy.wait(3000);
      cy.contains("edit product card").should("not.exist");
    });

  });
});

  xdescribe("etc",()=>{
    it("business info and terms", () => {
        //given
        const business_info_page = [product_detail_page, checkout_page, kemi_link_page];
        business_info_page.forEach((el) => {
          //when
          cy.visit("/"+`${el}`);
          cy.wait(3000);
          //then
          cy.get("*[class^='Footer_businessInfo']").children()
          .should("be.visible");

          //then
          cy.get("*[class^='Footer_terms']")
          .should("be.visible");
        });
      });
  });

  describe("Logout", () => {
    it("Logout", () => {
      cy.visit("/mykemi/personal-info");
      cy.get("*[class^='Button_smallInverse__']").click();

    });
  });