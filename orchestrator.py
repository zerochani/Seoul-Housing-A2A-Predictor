"""
전체 분석 과정(파이프라인)을 지휘하는 오케스트레이터의 코드를 모아놓은 파일입니다.
어떤 에이전트를 어떤 순서로 호출하고, 결과를 어떻게 종합할지 결정합니다.
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv
from agents import call_quantitative_analyst, call_qualitative_analyst

# .env 파일에서 환경 변수 로드
load_dotenv()


def generate_final_report(
    user_query: str, quant_analysis: str, qual_analysis: str
) -> str:
    """오케스트레이터 (Gemini Pro)가 최종 보고서를 생성"""
    print("🧠 오케스트레이터가 최종 보고서를 종합하고 있습니다...")
    try:
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        model = genai.GenerativeModel("gemini-1.5-flash-latest")

        prompt = f"""
        당신은 최고의 부동산 수석 애널리스트입니다.
        아래 두 전문 에이전트의 분석 결과를 바탕으로, 사용자의 질문에 대한 최종 종합 보고서를 작성해주세요.
        객관적이고 논리적인 결론을 도출해야 합니다.

        ---
        사용자 질문: {user_query}
        ---
        1. 계량 분석 에이전트 결과:
        {quant_analysis}
        ---
        2. 질적 분석 에이전트 결과:
        {qual_analysis}
        ---

        [최종 종합 보고서]
        """

        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"오케스트레이터 호출 오류: {e}"


def run_analysis_pipeline(user_query: str) -> str:
    """A2A 분석 파이프라인을 처음부터 끝까지 실행합니다."""
    print(f"🔍 사용자 요청: {user_query}")

    # 1. 각 전문 에이전트에게 분석 요청
    quant_result = call_quantitative_analyst(user_query)
    qual_result = call_qualitative_analyst(user_query)

    print("\n--- 계량 분석 결과 ---\n", quant_result)
    print("\n--- 질적 분석 결과 ---\n", qual_result)

    # 2. 오케스트레이터가 결과 종합
    final_report = generate_final_report(user_query, quant_result, qual_result)

    return final_report
