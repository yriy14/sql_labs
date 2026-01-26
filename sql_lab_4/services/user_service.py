from dao.user_dao import UserDao

class UserService:
    def __init__(self):
        self.dao = UserDao()

    def get_all_users(self):
        return self.dao.get_all()

    def create_user(self, data):
        return self.dao.create(data)

    def update_user(self, user_id, data):
        self.dao.update(user_id, data)

    def delete_user(self, user_id):
        self.dao.delete(user_id)