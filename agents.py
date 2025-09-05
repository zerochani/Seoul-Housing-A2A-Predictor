"""
실제로 LLM을 호출하여 분석을 수행하는 '일꾼' 에이전트들의 코드를 모아놓은 파일입니다.
"""

import ollama


def call_quantitative_analyst(topic: str) -> str:
    """계량 분석 에이전트 (Ollama - Llama 3) 호출"""
    print("🤖 계량 분석 에이전트에게 작업을 요청합니다...")
    try:
        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": f"{topic}에 대한 과거 데이터를 기반으로 통계적, 계량적 분석을 수행하고 향후 6개월간의 수치적 변동 예측치를 제시해줘. 근거 데이터와 함께 설명해줘.",
                }
            ],
        )
        return response["message"]["content"]
    except Exception as e:
        return f"계량 분석 에이전트 호출 오류: {e}"


def call_qualitative_analyst(topic: str) -> str:
    """질적 분석 에이전트 (Ollama - Custom Korean Model) 호출"""
    print("📰 질적 분석 에이전트에게 작업을 요청합니다...")
    try:
        response = ollama.chat(
            model="my-korean-model",  # 우리가 직접 만든 모델 이름으로 변경!
            messages=[
                {
                    "role": "user",
                    "content": f"{topic}에 영향을 미칠 수 있는 최신 정부 정책, 뉴스 기사, 시장 심리를 종합적으로 분석해줘. 긍정적 요인과 부정적 요인을 나누어 설명해줘.",
                }
            ],
        )
        return response["message"]["content"]
    except Exception as e:
        return f"질적 분석 에이전트 호출 오류: {e}"
