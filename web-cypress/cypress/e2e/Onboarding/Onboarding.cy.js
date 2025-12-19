describe("onboading", () => {
    beforeEach(() => {
        cy.set_cookies();
        cy.visit("/");
    });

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