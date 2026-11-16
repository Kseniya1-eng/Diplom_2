import allure

from helpers.generators import generate_user_payload


@allure.story('Создание пользователя')
class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user(self, user_api, created_user):
        with allure.step('Проверить, что пользователь создан успешно'):
            assert created_user['status_code'] == 200
            assert created_user['body']['success'] is True
            assert created_user['body']['user']['email'] == created_user['payload']['email']
            assert created_user['body']['user']['name'] == created_user['payload']['name']
            assert created_user['token'] is not None

        with allure.step('Удалить созданного пользователя'):
            user_api.delete_user(created_user['token'])

    @allure.title('Создание пользователя, который уже зарегистрирован')
    def test_create_existing_user(self, user_api, created_user):
        with allure.step('Проверить, что первый пользователь создан'):
            assert created_user['status_code'] == 200

        with allure.step('Создать пользователя с теми же данными повторно'):
            duplicate_response = user_api.create_user(created_user['payload'])

        with allure.step('Проверить, что повторное создание отклонено'):
            assert duplicate_response['status_code'] == 403
            assert duplicate_response['body']['success'] is False
            assert duplicate_response['body']['message'] == 'User already exists'

        with allure.step('Удалить созданного пользователя'):
            user_api.delete_user(created_user['token'])

    @allure.title('Создание пользователя без одного из обязательных полей')
    def test_create_user_without_required_field(self, user_api):
        with allure.step('Сформировать данные пользователя без поля name'):
            payload = generate_user_payload()
            del payload['name']

        with allure.step('Отправить запрос на создание пользователя'):
            response = user_api.create_user(payload)

        with allure.step('Проверить, что создание отклонено с ошибкой'):
            assert response['status_code'] == 403
            assert response['body']['success'] is False
            assert response['body']['message'] == 'Email, password and name are required fields'
