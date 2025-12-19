describe("side menu", () => {
    beforeEach(() => {
        cy.set_cookies();
        cy.visit("/");
    });

    it("Side menu", () => {
        //given
        let test_string = 'e2e';
        cy.visit("/mykemi");
        cy.get("*[class^='SideMenuIcon_']").click();
        cy.visit("mykemi/personal-info");
        cy.get("*[class^='Input_input__']").eq(1).type(test_string);
        cy.get("*[class^='Input_input__']").eq(2).clear().type("01012345678");
        cy.get("*[class^='Input_input__']").eq(3).clear().type(test_string+"@wired.company");
        //when
        cy.get("*[class^='Button_submitTop__']").click();
        //then
        cy.wait(3000);
        cy.contains(test_string).should("be.visible");
    });

    it("kemi analytics", () => {
        cy.visit("/mykemi");
        cy.get("*[class^='SideMenuIcon_']").click();
        cy.visit("mykemi/analytics/kemi/summary");
        cy.wait(3000);
        cy.get("*[class^='Tabs_item__']").eq(1).click();
        cy.wait(3000);
    });

    it("sales analytics", () => {
        //given
        cy.visit("/mykemi");
        cy.get("*[class^='SideMenuIcon_']").click();
        cy.visit("mykemi/analytics/sales/summary");
        cy.wait(3000);
        cy.get("*[class^='Tabs_item__']").eq(1).click();
        cy.wait(3000);
        cy.get("*[class^='Tabs_item__']").eq(2).click();
        cy.wait(3000);
    });
});