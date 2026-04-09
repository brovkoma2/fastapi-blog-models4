import logging
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from src.schemas.comments import CommentCreate, CommentResponse, CommentUpdate
from src.api.depends import (
    get_comments_by_post_use_case,
    get_create_comment_use_case,
    get_delete_comment_use_case,
    get_update_comment_use_case,
)
from src.domain.comment.use_cases import (
    GetCommentsByPostUseCase,
    CreateCommentUseCase,
    DeleteCommentUseCase,
    UpdateCommentUseCase,
)
from src.core.exceptions.domain_exceptions import DomainException
from src.api.exceptions import handle_domain_error

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/comments", tags=["Comments"])


@router.get("/post/{post_id}", response_model=List[CommentResponse])
async def get_comments_by_post(
    post_id: int,
    use_case: GetCommentsByPostUseCase = Depends(get_comments_by_post_use_case),
):
    try:
        return await use_case.execute(post_id)
    except DomainException as e:
        raise handle_domain_error(e)


@router.post("/", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
async def create_comment(
    comment_data: CommentCreate,
    author_id: int,
    use_case: CreateCommentUseCase = Depends(get_create_comment_use_case),
):
    try:
        return await use_case.execute(comment_data, author_id)
    except DomainException as e:
        raise handle_domain_error(e)


@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment(
    comment_id: int,
    use_case: DeleteCommentUseCase = Depends(get_delete_comment_use_case),
):
    try:
        await use_case.execute(comment_id)
        return None
    except DomainException as e:
        raise handle_domain_error(e)


@router.put("/{comment_id}", response_model=CommentResponse)
async def update_comment(
    comment_id: int,
    comment_data: CommentUpdate,
    use_case: UpdateCommentUseCase = Depends(get_update_comment_use_case),
):
    try:
        comment = await use_case.execute(comment_id, comment_data)
        if not comment:
            raise HTTPException(status_code=404, detail="Comment not found")
        return comment
    except DomainException as e:
        raise handle_domain_error(e)