from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator


class Dokuman(BaseModel):
    """Dokuman modeli."""

    model_config = ConfigDict(extra="forbid")

    baslik: str = Field(min_length=1, max_length=200)
    icerik: str = Field(min_length=1, max_length=10000)

    @field_validator("baslik")
    @classmethod
    def baslik_bosluk_olmamali(cls, v: str) -> str:
        temiz = v.strip()
        if not temiz:
            raise ValueError("Baslik sadece bosluk olamaz")
        return temiz


print("--- Forbid ile fazladan alan ---")
try:
    d = Dokuman(
        baslik="Raporum",
        icerik="Metin",
        id=999,
        is_admin=True,
        owner_email="user@example.com",
    )
    print("GECTI:", d)
except ValidationError as e:
    print("REDDEDILDI!")
    for hata in e.errors():
        print(" -", hata["loc"], "->", hata["type"])

print("\n--- Temiz veri ---")
d2 = Dokuman(baslik="Raporum", icerik="Metin")
print("GECTI:", d2)
