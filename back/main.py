from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserInput(BaseModel):
    interest: str
    personality: str
    work_style: str


@app.post("/recommend")
def recommend(data: UserInput):

    # 1. 직무 추천 기본 로직
    if data.interest == "데이터":
        job = "퍼포먼스 마케터"
        description = "데이터 분석과 광고 성과 측정에 강점을 가진 직무입니다."

    elif data.interest == "SNS":
        job = "콘텐츠 마케터"
        description = "SNS 콘텐츠 기획과 트렌드 분석에 적합한 직무입니다."

    elif data.interest == "광고":
        job = "브랜드 마케터"
        description = "브랜드 이미지 구축과 캠페인 기획에 적합한 직무입니다."

    elif data.interest == "고객관리":
        job = "CRM 마케터"
        description = "고객 데이터 기반 마케팅과 CRM 전략 수립에 적합한 직무입니다."

    else:
        job = "마케팅 전략가"
        description = "전반적인 마케팅 전략 수립에 적합한 직무입니다."

    # 2. 성격 기반 설명 추가
    if "분석" in data.personality:
        description += " 분석적인 성향이 있어 데이터 기반 의사결정에 강점을 보일 수 있습니다."

    elif "창의" in data.personality:
        description += " 창의적인 성향이 있어 새로운 아이디어를 기획하는 데 유리합니다."

    elif "외향" in data.personality:
        description += " 사람들과의 소통 능력을 활용할 수 있는 직무입니다."

    # 3. 업무 스타일 기반 설명 추가
    if "꼼꼼" in data.work_style:
        description += " 세부적인 업무를 정확하게 수행하는 데 적합합니다."

    elif "도전" in data.work_style:
        description += " 새로운 프로젝트와 캠페인에 적극적으로 참여할 수 있습니다."

    return {
        "job": job,
        "description": description
    }