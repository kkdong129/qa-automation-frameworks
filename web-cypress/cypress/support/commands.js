const kemi_token = Cypress.env("kemi_token");
const login_type = Cypress.env("login_type");
const oauth_token = Cypress.env("oauth_token");
/*
Cypress.Commands.add('clickLink', (label) => {
    cy.get('a').contains(label).click()
})
*/

/*
쿠키에 엑세스 토큰을 세팅합니다.
*/
Cypress.Commands.add('set_cookies', () => {
    cy.setCookie("kemi-access-token", kemi_token);
    cy.setCookie("kemi-login-type", login_type);
    cy.setCookie(login_type.toLowerCase()+"-access-token", oauth_token);
});


Cypress.Commands.add('delete_all_card', () => {
    cy.visit("/mykemi");
    Cypress.on("fail", (error, runnable) => {
        if (!error.message.includes("[data-rbd-draggable-id]")) {
        
        };
    });
    cy.get("[data-rbd-draggable-id]").then($elements => {
        let card_count = $elements.length;
        for (let i = 0; i < card_count; i++){
        cy.get("[data-rbd-draggable-id]").last().click();
        cy.get("*[class^='Button_menuModalAlert__']").click({ force: true });
        cy.get("*[class^='Button_menuModalAlert__']").click({ force: true });
        };
    });
});

Cypress.Commands.add('current_url', () => {
    cy.url().then(url => {
        const getUrl = url;
        cy.log('Current URL is : '+getUrl);
        return getUrl;
    });
});