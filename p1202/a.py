class tourPlan(BaseModel):
    title : str = Field(description="요리 제목")
    ingredient : str = Field(description="요리재료")
    period : str = Field(description="요리시간")
    squences : str = Field(description="요리순서")
    course : list[str] = Field(
        length=2,
        description="추천할 요리"
        )
    cook_note: str = Field(description='요리안내')