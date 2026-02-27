from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """주어진 도시의 날씨를 알려주는 함수"""
    return f"{city}의 날씨는 맑음, 23도 입니다."





