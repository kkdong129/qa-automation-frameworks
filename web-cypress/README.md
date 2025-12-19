# kemi-e2e

## Settings
### 1.cypress.env.json 파일을 아래와 같이 생성하고 토큰을 붙여넣기해주세요.
```sh
{
    "kemi_Token" : "{enter kemi access token}",
    "login_Type":"{enter login type}",
    "oauth_token":"{enter sns access token}",
    "product_Id" : "{enter test product id}",
    "kemi_Id" : "{enter kemi link name}",
    "short_waiting_time" : 3000,
    "long_waiting_time" : 10000
}
```
### 2.cypress.json 파일의 baseUrl을 확인해주세요.
```sh
#케미 서버 환경
dev: https://sample-dev.com
stage: https://sample-stage.com
prodution: https://sample-prod.com
```
## Commands
```sh
# 테스트 실행
npm run cypress
```
