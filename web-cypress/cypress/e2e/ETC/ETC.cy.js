describe("etc", () => {
  beforeEach(() => {
    cy.set_cookies();
    cy.visit("/");
  });

  it("product detail terms", () => {
      //given
      cy.visit("/mykemi/products/"+Cypress.env("product_id"));
      cy.get("*[class^='Button_default__']").click();
      cy.get("*[class^='Input_input__']").first().clear().type("terms test");
      cy.get("*[class^='Button_submitTop__']").click();
      cy.wait(Cypress.env("short_waiting_time"));
      //when
      // cy.url().then(url => {
      //     const getUrl = url
      //     cy.visit(getUrl);
      // });
      cy.visit('/e2e');
      cy.get("*[class^='CardBox_cardBox__']").last().click();
      cy.wait(Cypress.env("short_waiting_time"));
      //then
      cy.get("*[class^='Footer_businessInfo']").children()
      .should("be.visible");
      //then
      cy.get("*[class^='Footer_terms']")
      .should("be.visible");
  });

  it("logout", () => {    
    cy.visit("/mykemi/personal-info");
    cy.get("*[class^='Button_smallInverse__']").click();
  });
});