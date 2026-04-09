from src.domain.user.use_cases import (
    GetUsersUseCase,
    GetUserByIdUseCase,
    CreateUserUseCase,
    UpdateUserUseCase,
    DeleteUserUseCase
)
from src.domain.category.use_cases import (
    GetCategoriesUseCase,
    GetCategoryByIdUseCase,
    CreateCategoryUseCase,
    UpdateCategoryUseCase,
    DeleteCategoryUseCase
)
from src.domain.post.use_cases import (
    GetPostsUseCase,
    GetPostByIdUseCase,
    CreatePostUseCase,
    UpdatePostUseCase,
    DeletePostUseCase
)
from src.domain.comment.use_cases import (
    GetCommentsByPostUseCase,
    CreateCommentUseCase,
    DeleteCommentUseCase,
    UpdateCommentUseCase
)
from src.domain.location.use_cases import (
    GetLocationsUseCase,
    GetLocationByIdUseCase,
    CreateLocationUseCase,
    UpdateLocationUseCase,
    DeleteLocationUseCase
)

def get_posts_use_case() -> GetPostsUseCase:
    return GetPostsUseCase()

def get_post_by_id_use_case() -> GetPostByIdUseCase:
    return GetPostByIdUseCase()

def get_create_post_use_case() -> CreatePostUseCase:
    return CreatePostUseCase()

def get_update_post_use_case() -> UpdatePostUseCase:
    return UpdatePostUseCase()

def get_delete_post_use_case() -> DeletePostUseCase:
    return DeletePostUseCase()

def get_users_use_case() -> GetUsersUseCase:
    return GetUsersUseCase()

def get_user_by_id_use_case() -> GetUserByIdUseCase:
    return GetUserByIdUseCase()

def get_create_user_use_case() -> CreateUserUseCase:
    return CreateUserUseCase()

def get_update_user_use_case() -> UpdateUserUseCase:
    return UpdateUserUseCase()

def get_delete_user_use_case() -> DeleteUserUseCase:
    return DeleteUserUseCase()

def get_categories_use_case() -> GetCategoriesUseCase:
    return GetCategoriesUseCase()

def get_category_by_id_use_case() -> GetCategoryByIdUseCase:
    return GetCategoryByIdUseCase()

def get_create_category_use_case() -> CreateCategoryUseCase:
    return CreateCategoryUseCase()

def get_update_category_use_case() -> UpdateCategoryUseCase:
    return UpdateCategoryUseCase()

def get_delete_category_use_case() -> DeleteCategoryUseCase:
    return DeleteCategoryUseCase()

def get_comments_by_post_use_case() -> GetCommentsByPostUseCase:
    return GetCommentsByPostUseCase()

def get_create_comment_use_case() -> CreateCommentUseCase:
    return CreateCommentUseCase()

def get_delete_comment_use_case() -> DeleteCommentUseCase:
    return DeleteCommentUseCase()

def get_update_comment_use_case() -> UpdateCommentUseCase:
    return UpdateCommentUseCase()

def get_locations_use_case() -> GetLocationsUseCase:
    return GetLocationsUseCase()

def get_location_by_id_use_case() -> GetLocationByIdUseCase:
    return GetLocationByIdUseCase()

def get_create_location_use_case() -> CreateLocationUseCase:
    return CreateLocationUseCase()

def get_update_location_use_case() -> UpdateLocationUseCase:
    return UpdateLocationUseCase()

def get_delete_location_use_case() -> DeleteLocationUseCase:
    return DeleteLocationUseCase()