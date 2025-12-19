describe("card", () => {
    beforeEach(() => {
        cy.set_cookies();
        cy.visit("/");
    });

    it("add link card", () => {
        //given
        let test_string = "e2e link card";
        cy.visit("/mykemi/links/add");
        cy.get("*[class^='Input_input__']").eq(0).type(test_string);
        cy.get("*[class^='Input_input__']").eq(1).type(test_string);
        cy.get("*[class^='Input_input__']").eq(2).type(test_string);
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains(test_string).should("be.visible");
    });
  
    it("edit link card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalDefault__']").click();
        cy.get("*[class^='Input_input__']").eq(1).clear().type("edit link card");
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit link card").should("be.visible");
    });

    it("delete link card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //when
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit link card").should("not.exist");
    });

    it("add text card", () => {
        //given
        let test_string = "e2e text card";
        cy.visit("/mykemi/text-card/add");
        cy.get("*[class^='Textarea_textarea__']").type(test_string);
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains(test_string).should("be.visible");
    });

    it("edit text card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalDefault__']").click();
        cy.get("*[class^='Textarea_textarea__']").clear().type("edit text card");
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit text card").should("be.visible");
    });

    it("delete text card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //when
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit text card").should("not.exist");
    });

    it("add product card", () => {
        //given
        let test_string = "e2e product card";
        cy.visit("/mykemi/products/"+Cypress.env("product_id"));
        cy.get("*[class^='Button_default__']").click();
        cy.get("*[class^='Input_input__']").first().clear().type(test_string);
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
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
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit product card").should("be.visible");
    });

    it("delete product card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //when
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit product card").should("not.exist");
    });

    it("add music card", () => {
        //given
        let test_string = "e2e music card";
        cy.visit("/mykemi/music-card/add");
        cy.get("*[class^='Input_input__']").eq(0).type("https://open.spotify.com/playlist/37i9dQZF1DX9jVKQ9Qb4yD?si=3fdbe7fd2d6f4c7a");
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("Welcome to Premium").should("be.visible");
    });
  
    it("edit music card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalDefault__']").click();
        cy.wait(Cypress.env("short_waiting_time"));
        cy.get("*[class^='Input_input__']").eq(1).clear().type("edit music card");
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit music card").should("be.visible");
    });

    it("delete music card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //when
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit music card").should("not.exist");
    });

    it("add video card", () => {
        //given
        let test_string = "e2e video card";
        cy.visit("/mykemi/video-card/add");
        cy.get("*[class^='Input_input__']").eq(0).type("https://youtu.be/qMwzWk81tVM");
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("[inflaylist] 공부/작업 할 때 집중해서 듣기 좋은 음악✍ | 4 hour playlist | lofi, piano | 직장인 | 대학생 | 프리랜서 | 취준생").should("be.visible");
    });
  
    it("edit video card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalDefault__']").click();
        cy.wait(Cypress.env("short_waiting_time"));
        cy.get("*[class^='Input_input__']").eq(0).clear().type("https://vimeo.com/254069548");
        cy.wait(Cypress.env("short_waiting_time"));
        cy.get("*[class^='Input_input__']").eq(1).clear().type("edit video card");
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit video card").should("be.visible");
    });

    it("delete video card", () => {
        //given
        cy.get("*[class^='CardBox_cardBox__']").last().click();
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //when
        cy.get("*[class^='Button_menuModalAlert__']").click();
        //then
        cy.wait(Cypress.env("short_waiting_time"));
        cy.contains("edit video card").should("not.exist");
    });
});