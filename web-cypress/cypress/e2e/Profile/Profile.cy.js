describe("profile", () => {
  beforeEach(() => {
    cy.set_cookies();
    cy.visit("/");
  });    
  
  it("save name, link, bio", () => {
    //given
    let test_string = "e2e";
      cy.visit("/mykemi/edit-profile");
    cy.get("*[class^='Input_input__']").eq(0).clear().type(test_string);
    cy.get("*[class^='Input_input__']").eq(1).clear().type(test_string);
    cy.get("*[class^='Textarea_textarea__']").clear().type(test_string);
    //when
    cy.get("*[class^='Button_submitTop__']").click();
    //then
    cy.wait(Cypress.env("short_waiting_time"));
    cy.get("*[class^='Profile_profile__'").should("be.visible");
    cy.get("*[class^='Text_common__']").eq(2).invoke("text").should("eq", test_string);
    cy.get("*[class^='Text_common__']").eq(3).invoke("text").should("eq", "kemi.io/"+test_string);
    cy.get("*[class^='Text_common__']").eq(4).invoke("text").should("eq", test_string);
  });

  it("add sns", () => {
    //given
    cy.visit("/mykemi/social");
    let test_string = "e2e_social";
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
    cy.wait(Cypress.env("short_waiting_time"));
    cy.get("a[href*="+test_string).should("be.visible").and("have.attr", "href");
  });

  it("delete sns", () => {
    //given
    cy.visit("/mykemi/social");
    for (let i = 0; i < 7; i++) {
      cy.get("*[class^='Input_input__']").eq(i).clear();
    };
    //then
    cy.get("*[class^='Text_common__']").eq(1).click();
    cy.wait(Cypress.env("short_waiting_time"));
    cy.contains("a[href*=").should("not.exist");
  });
});