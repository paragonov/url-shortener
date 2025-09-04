from src.services.repository import UrlsRepository


class RedirectsRepository(UrlsRepository):
    async def get_by_code_and_update_counter(self, code: str):
        model = await self.get_by_code(code=code)

        if model is None:
            return None

        model.counter += 1
        await self.update(code=code, model=model)

        return model