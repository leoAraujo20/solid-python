from pydantic import EmailStr, BaseModel


class Email(BaseModel):
    address: EmailStr

    def domain(self) -> str:
        return self.address.split("@")[1]
