from fastapi import Depends, status, APIRouter
from schemas.post import PostIn, Foo, PostUpdateIn
from views.post import PostOut
from security import login_required
from services.post import PostService

router = APIRouter(prefix="/posts", dependencies=[Depends(login_required)], tags=["posts"])
service = PostService()

# fake_db = [
#     {"title": "Criando uma aplicação com Django", "date": datetime.now(UTC), "published": True},
#     {"title": "Internacionalizando uma app Flask", "date": datetime.now(UTC), "published": True},
#     {"title": "Criando uma aplicação com FastAPI", "date": datetime.now(UTC), "published": True},
#     {"title": "Internacionalizando uma app Starlette", "date": datetime.now(UTC), "published": True}
# ]

@router.get("/", response_model=list[PostOut])
async def read_posts(skip: int = 0, limit: int = 10, published: bool = True):
# def read_posts(skip: int = 0, limit: int = len(fake_db), published: bool = True):
#     return [post for post in fake_db[skip:skip + limit] if post['published'] is published]
    return await service.read_all(published=published, limit=limit, skip=skip)
    
# def read_posts(
#     response: Response, 
#     published: bool, 
#     limit: int,
#     skip: int=0, 
#     ads_id : Annotated[str | None, Cookie()]= None, 
#     user_agent: Annotated[str | None, Header()] = None
#     ):
#     print(f"Cookie: {ads_id}")
#     print(f"User-Agent: {user_agent}")
#     response.set_cookie(key="user", value="test_cookie")
#     posts= []
#     for post in fake_db:
#         if len(post) == limit:
#             break
#         if post['published'] is published:
#             posts.append(post)
#     return posts

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=PostOut)
async def create_post(post_data: PostIn):
    post_id = await service.create(post_data=post_data)
    return await service.read(id=post_id)

@router.get("/{id}", response_model=PostOut)
async def read_post(id: int):
    return await service.read(id=id)

@router.patch("/{id}", response_model=PostOut)
async def update_post(id: int, post_data: PostUpdateIn):
    return await service.update(id=id, post_data=post_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
async def delete_post(id: int):
    return await service.delete(id=id)

# @router.get("/{framework}", response_model=PostOut)
# def read_framework_posts(framework: str):
#     return {"posts": [
#                         {"title": f"Criando uma aplicação com {framework}", "date": datetime.now(UTC)},
#                         {"title": f"Internacionalizando uma app {framework}", "date": datetime.now(UTC)}
#                 ]
#         }

# @app.get("/")
# def read_root():
#     return {"Hello": "World"}
@router.get("/foobar/", response_model=Foo)
def read_foo_bar()-> dict[str, str]:
    return {"bar": "bar", "message": "Hello World"}
