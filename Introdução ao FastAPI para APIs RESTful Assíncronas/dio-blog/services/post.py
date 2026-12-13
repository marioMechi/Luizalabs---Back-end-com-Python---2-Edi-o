from database import database
from fastapi import HTTPException, status
from model.post import post as post_table
from schemas.post import PostIn, PostUpdateIn
from typing import Any

class PostService:
    async def read_all(self, published: bool, limit: int, skip: int=0) -> list[Any]:
        query = post_table.select().where(post_table.c.published == published).limit(limit).offset(skip)
        return await database.fetch_all(query=query)
    
    async def create(self, post_data: PostIn)-> int:
        command = post_table.insert().values(title=post_data.title, 
                                            content=post_data.content, 
                                            published_at=post_data.published_at, 
                                            published=post_data.published)   
        return await database.execute(command)
    
    async def read(self, id: int) -> Any:
        return await self.__get_by_id(id=id)
    
    async def update(self, id: int, post_data: PostUpdateIn) -> Any:
        total = await self.count(id=id)
        if not total:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
        data = post_data.model_dump(exclude_unset=True)
        command = post_table.update().where(post_table.c.id == id).values(**data)
        await database.execute(command)
        return await self.__get_by_id(id=id)
    
    async def delete(self, id: int)-> None:
        total = await self.count(id=id)
        if not total:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
        command = post_table.delete().where(post_table.c.id == id)
        await database.execute(command)

    async def count(self, id: int)-> int:
        query = post_table.select().with_only_columns(post_table.c.id).where(post_table.c.id == id)
        result = await database.fetch_one(query=query)
        return int(result is not None)
    
    async def __get_by_id(self, id: int) -> Any:
        query = post_table.select().where(post_table.c.id == id)
        post = await database.fetch_one(query=query)
        if not post:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
        return post
        
