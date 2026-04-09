class DatabaseException(Exception):
    pass


class UserNotFoundException(DatabaseException):
    pass


class UserAlreadyExistsException(DatabaseException):
    pass


class CategoryNotFoundException(DatabaseException):
    pass


class CategoryAlreadyExistsException(DatabaseException):
    pass


class PostNotFoundException(DatabaseException):
    pass


class CommentNotFoundException(DatabaseException):
    pass


class LocationNotFoundException(DatabaseException):
    pass