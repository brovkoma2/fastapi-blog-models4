class DomainException(Exception):

    def __init__(self, message: str):
        self._message = message
        super().__init__(message)

    def get_detail(self) -> str:
        return self._message


class UserNotFoundByLoginException(DomainException):

    def __init__(self, login: str):
        self.login = login
        super().__init__(f"User with login '{login}' not found")

    def get_detail(self) -> str:
        return f"User with login '{self.login}' not found"


class UserNotFoundByIdException(DomainException):

    def __init__(self, user_id: int):
        self.user_id = user_id
        super().__init__(f"User with id {user_id} not found")

    def get_detail(self) -> str:
        return f"User with id {self.user_id} not found"


class UserLoginIsNotUniqueException(DomainException):

    def __init__(self, login: str):
        self.login = login
        super().__init__(f"User with login '{login}' already exists")

    def get_detail(self) -> str:
        return f"User with login '{self.login}' already exists"


class UserEmailIsNotUniqueException(DomainException):

    def __init__(self, email: str):
        self.email = email
        super().__init__(f"User with email '{email}' already exists")

    def get_detail(self) -> str:
        return f"User with email '{self.email}' already exists"


class CategoryNotFoundByIdException(DomainException):

    def __init__(self, category_id: int):
        self.category_id = category_id
        super().__init__(f"Category with id {category_id} not found")

    def get_detail(self) -> str:
        return f"Category with id {self.category_id} not found"


class CategorySlugIsNotUniqueException(DomainException):

    def __init__(self, slug: str):
        self.slug = slug
        super().__init__(f"Category with slug '{slug}' already exists")

    def get_detail(self) -> str:
        return f"Category with slug '{self.slug}' already exists"


class PostNotFoundByIdException(DomainException):

    def __init__(self, post_id: int):
        self.post_id = post_id
        super().__init__(f"Post with id {post_id} not found")

    def get_detail(self) -> str:
        return f"Post with id {self.post_id} not found"


class CommentNotFoundByIdException(DomainException):

    def __init__(self, comment_id: int):
        self.comment_id = comment_id
        super().__init__(f"Comment with id {comment_id} not found")

    def get_detail(self) -> str:
        return f"Comment with id {self.comment_id} not found"


class LocationNotFoundByIdException(DomainException):

    def __init__(self, location_id: int):
        self.location_id = location_id
        super().__init__(f"Location with id {location_id} not found")

    def get_detail(self) -> str:
        return f"Location with id {self.location_id} not found"