"""
프로젝트의 시작점(Entry Point)입니다.
사용자로부터 입력을 받고, 오케스트레이터를 실행시키는 역할만 담당합니다.
"""
import sys
from orchestrator import run_analysis_pipeline

if __name__ == "__main__":
    # (별도 터미널에서 'ollama serve'가 실행 중이어야 합니다)

    if len(sys.argv) < 2:
        print("사용법: python main.py \"분석하고 싶은 내용을 입력하세요\"")
        sys.exit(1)

    user_query = sys.argv[1]
    
    # 오케스트레이터의 메인 파이프라인을 호출합니다.
    final_report = run_analysis_pipeline(user_query)

    print("\n================ 최종 보고서 ================\n")
    print(final_report)