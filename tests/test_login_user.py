import allure

from helpers.generators import generate_user_payload


@allure.story('Логин пользователя')
class TestLoginUser:

    @allure.title('Логин под существующим пользователем')
    def test_login_existing_user(self, user_api, created_user, registered_user_token):
        with allure.step('Отправить запрос на вход с корректными данными'):
            response = user_api.login_user(created_user['payload'])

        with allure.step('Проверить, что вход выполнен успешно'):
            assert response['status_code'] == 200
            assert response['body']['success'] is True
            assert response['body']['user']['email'] == created_user['payload']['email']
            assert response['token'] is not None

    @allure.title('Логин с неверным логином и паролем')
    def test_login_wrong_credentials(self, user_api):
        with allure.step('Сформировать данные несуществующего пользователя'):
            payload = generate_user_payload()

        with allure.step('Отправить запрос на вход с неверными данными'):
            response = user_api.login_user(payload)

        with allure.step('Проверить, что вход отклонён'):
            assert response['status_code'] == 401
            assert response['body']['success'] is False
            assert response['body']['message'] == 'email or password are incorrect'
